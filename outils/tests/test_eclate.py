from copy import deepcopy
from math import dist, pi, sin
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

    def test_tour_du_quatrieme(self):
        plateau = Plateau(Path(__file__).resolve().parents[2] / "docs" / "cartes" / "004-v1")
        tour = assembler(plateau, "tour")
        self.assertEqual((tour["etage"], tour["diametre"], tour["hauteur"]), (4, 216, 100))
        plans = tour["niveaux"]
        self.assertEqual(len(plans), 20)
        self.assertEqual(set(tour["cotes"]), {"C095", "C096", "C097", "C098", "C099", "C100"})
        self.assertEqual(set(tour["passages"]), {25, 26, 32, 33, 34, 36})
        c = plateau.cfg["raccords"]["sortie"]["aplomb_m"]
        self.assertAlmostEqual(dist(plans[0]["spine"][0][:2], c), tour["diametre"]/2, places=4)
        self.assertEqual(plans[-1]["spine"][-1], [*c, 100])
        for a, b in zip(plans, plans[1:]):
            self.assertEqual(a["spine"][-1], b["spine"][0])
            self.assertGreater(len(a["annexes"]), 12)
            connus = {tuple(p[:2]) for p in a["spine"]}
            for depart, arrivee in a["annexes"]:
                self.assertIn(tuple(depart), connus)
                self.assertNotIn(tuple(arrivee), connus)
                connus.add(tuple(arrivee))
        x, y = c
        refuge = plans[9]
        self.assertEqual([p[:2] for p in refuge["spine"][4:7]], [[x+12, y+10], [x+12, y], [x+12, y-10]])
        self.assertEqual(refuge["annexes"][0], [[x+12, y], [x, y]])
        salle = plans[17]
        a, b = salle["annexes"][0]
        self.assertEqual(salle["pieces"][0][4], "cache")
        self.assertLessEqual(dist(a, b) - salle["pieces"][0][2]/2 - salle["width"]/2, 3)
        self.assertEqual(plans[19]["pieces"][1][3:5], [50, "granit"])
        self.assertEqual(plans[19]["stairs"][0]["marches"], 80)
        for q in plans:
            self.assertEqual(q["stations"][0]["point"], q["spine"][0])
            self.assertEqual(q["stations"][-1]["point"], q["spine"][-1])
            self.assertEqual(q["stairs"][0]["fin"], len(q["spine"]) - 1)
            self.assertTrue(all(u[2] <= v[2] for u, v in zip(q["spine"], q["spine"][1:])))

    def test_tour_du_desert(self):
        plateau = Plateau(Path(__file__).resolve().parents[2] / "docs" / "cartes" / "006-v1")
        tour = assembler(plateau, "tour")
        self.assertEqual((tour["etage"], tour["diametre"], tour["hauteur"]), (6, 52.6, 100))
        self.assertAlmostEqual(tour["diametre"] * sin(2*pi/5), 50, delta=.04)
        self.assertAlmostEqual(tour["diametre"] * sin(pi/5), 30.9, delta=.04)
        plans = tour["niveaux"]
        self.assertEqual(len(plans), 10)
        self.assertEqual(set(tour["cotes"]), {"C144", "C277", "C278", "C279", "C280"})
        self.assertEqual(plans[-1]["chambre"], "etoile")
        self.assertEqual(plans[-1]["spine"][-1], [3360, 2720, 100])
        self.assertTrue(all(p["facettes"] == 5 for p in plans))
        for a, b in zip(plans, plans[1:]):
            self.assertEqual(a["spine"][-1], b["spine"][0])
            self.assertGreaterEqual(len(a["annexes"]), 6)
        for q in plans:
            e = q["stairs"][0]
            self.assertLessEqual(q["height"]/e["marches"], .18)
            self.assertEqual(q["spine"][e["fin"]][2], q["stations"][-1]["point"][2])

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
