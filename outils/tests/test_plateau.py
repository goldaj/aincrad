"""Contrôles locaux de l'atelier. Exécuter depuis la racine avec unittest discover."""

import math
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from atelier.plateau import Cadre, Plateau, centieme  # noqa: E402
from audit.zones import different, egal, observer, temoins  # noqa: E402


class Lecture(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = Plateau()

    def test_origine_et_limites(self):
        r = self.p.relief
        for x, y in ((-5000, 0), (5000, 0), (0, 5000), (0, -5000), (0, 0)):
            self.assertTrue(math.isfinite(r.altitude(x, y)))
        self.assertIsNone(r.altitude(5000, 0.1))
        self.assertIsNone(r.altitude(-5000, 100))
        self.assertTrue(math.isfinite(r.altitude(4998, 1)))
        self.assertEqual(centieme(-1.125), -1.12)
        self.assertEqual(centieme(1.125), 1.13)
        self.assertIsNone(centieme(None))

    def test_cadre_debordant(self):
        z = self.p.extraire(self.p.cadrer(xy=(-5000, 0), cote=100))
        t = z["terrain"]
        self.assertEqual((t["x0"], t["y0"]), (-5050, -50))
        self.assertEqual((t["lignes"], t["colonnes"]), (11, 11))
        self.assertIsNone(t["z_m"][0][0])
        self.assertTrue(math.isfinite(t["z_m"][5][5]))
        self.assertFalse(Cadre(0, 0, 100).contient(dict(x=50.01, y=0)))
        self.assertTrue(Cadre(0, 0, 100).contient(dict(x=-50, y=50)))

    def test_horunka(self):
        z = self.p.extraire(self.p.cadrer(lieu="horunka"))
        self.assertEqual(z["format"], "aincrad.zone/1")
        self.assertEqual((len(z["objets"]), len(z["reperes"])), (89, 12))
        batiments = [q for q in z["objets"] if q["type"] != "arbre"]
        self.assertEqual(len(batiments), 10)
        self.assertEqual(batiments[0]["id"], "E22379")
        self.assertEqual(batiments[0]["sol"], 2.1)
        self.assertEqual(z["terrain"]["x0"], -2960)
        self.assertEqual(z["terrain"]["y0"], 90)
        fiche = next(s for s in z["reperes"] if s["id"] == "horunka")
        self.assertIn("L045", fiche["lectures"])
        self.assertEqual(fiche["fans"], ["F004"])
        self.assertEqual(fiche["origine"], "œuvre")

    def test_provenance_des_cartes_libres(self):
        plateau = Plateau(Path(__file__).resolve().parents[2] / "docs" / "cartes" / "036-v1")
        for nom, origine in (("place", "œuvre"), ("ville", "projet"), ("coteau", "fans"), ("orgues", "invention")):
            with self.subTest(lieu=nom):
                zone = plateau.extraire(plateau.cadrer(lieu=nom, cote=100))
                site = next(s for s in zone["reperes"] if s["id"] == nom)
                self.assertEqual(site["origine"], origine)
                self.assertTrue(site["invention"])
                for cle in ("pointDepart", "extrapolation"):
                    self.assertEqual(bool(site[cle]), origine != "invention")
                if origine == "invention":
                    self.assertFalse(site["lectures"] or site["cotes"] or site["fans"])
                elif origine == "fans":
                    self.assertIn("F130", site["fans"])
                else:
                    self.assertIn("L002", site["lectures"])

    def test_centre_sur_objet(self):
        c = self.p.cadrer(objet="e22379", cote=100)
        self.assertEqual((c.x, c.y, c.objet), (-2835, 205, "E22379"))
        self.assertEqual(self.p.extraire(c)["cadre"]["objet"], "E22379")
        self.assertNotIn("plateau", [s["id"] for s in self.p.extraire(self.p.cadrer(xy=(0, 0)))["reperes"]])

    def test_refus(self):
        for args in [
            dict(lieu="introuvable"),
            dict(objet="E00000"),
            dict(xy=(0, 5000.1)),
            dict(xy=(math.nan, 0)),
            dict(xy=(1, 2), cote=123),
            dict(objet="E00002", lieu="cite"),
            {},
        ]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                self.p.cadrer(**args)

    def test_mosaique(self):
        t = list(self.p.tuiles(self.p.cadrer(lieu="horunka"), 25))
        self.assertEqual(t, ["52", "d808", "d809", "d848", "d849"])
        self.assertEqual(
            list(self.p.tuiles(self.p.cadrer(xy=(0, 0), cote=100)))[:4], ["44", "45", "54", "55"]
        )
        with self.assertRaises(ValueError):
            list(self.p.tuiles(self.p.cadrer(lieu="cite"), -1))

    def test_flux_enveloppe_windows(self):
        # NamedTemporaryFile est itérable, mais next(f) n’est pas portable entre les systèmes.
        class Exemple:
            plan = {"implantations": 0}
            objets, sites = {}, {}

        with tempfile.TemporaryDirectory() as dossier, tempfile.NamedTemporaryFile(mode="w+b") as f:
            f.write(b"[]\n")
            f.seek(0)
            obs = observer(Exemple(), f, Path(dossier))
            self.assertEqual(obs["cadres"], 0)
            self.assertFalse(any(obs["ecarts"].values()))

    def test_temoin(self):
        self.assertEqual(sum(temoins().values()), 5)
        self.assertFalse(egal([0], [False]))
        self.assertFalse(egal([1, 2], [2, 1]))
        self.assertTrue(egal({"a": 1, "b": 2}, {"b": 2.0, "a": 1.0}))
        self.assertTrue(different({}, {}))
        self.assertFalse(egal(math.nan, math.nan))


if __name__ == "__main__":
    unittest.main()
