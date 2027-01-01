"""Contrats des accès verticaux, sans charger les terrains ni les modules de maillage."""
import csv
from copy import deepcopy
import json
from pathlib import Path
import sys
import unittest

RACINE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE / "outils" / "plateau"))
from raccords_plan import edition, verifier_liaison  # noqa: E402


def lire(n, fichier="atelier.json"):
    chemin = RACINE / "docs" / "cartes" / edition(n) / fichier
    return json.loads(chemin.read_text(encoding="utf-8-sig"))


class Raccords(unittest.TestCase):
    def test_derniers_paliers(self):
        for n in range(1, 100):
            cfg = lire(n)
            with self.subTest(etage=n):
                voisin = lire(n + 1)
                if n != 1:
                    verifier_liaison(cfg, voisin)
                serie = cfg.get("series", {}).get("tour")
                if not serie:
                    self.assertNotIn("niveau", cfg["raccords"]["sortie"])
                    continue
                dernier = serie["niveaux"][-1]
                salle = lire(n, "donnees/interieurs.json")["interiors"][dernier]
                self.assertEqual(salle["level"], len(serie["niveaux"]))
                x, y, z = salle["spine"][-1]
                if n == 1:
                    # Le plan du 001 s'arrête au pied de la dernière volée.
                    debut = voisin["raccords"]["entree"]
                    self.assertEqual(debut["depuis"], dict(edition=cfg["edition"], niveau=dernier,
                                                           station=salle["stations"][-1]["name"]))
                    self.assertEqual(debut["aplomb_m"], [x, y])
                    self.assertAlmostEqual(salle["h"] + salle["height"] - z, 10.8)
                else:
                    sortie = cfg["raccords"]["sortie"]
                    self.assertEqual(sortie["niveau"], dernier)
                    self.assertEqual(sortie["aplomb_m"], [x, y])
                    self.assertEqual(sortie.get("z_dans_tour_m", sortie.get("z_local_m")), z)
                    self.assertAlmostEqual(salle["h"] + salle["height"], z)
        self.assertNotIn("sortie", lire(100)["raccords"])

    def test_reperes_de_chaque_cote(self):
        for n in range(2, 101):
            with self.subTest(etage=n):
                cfg = lire(n)
                chemin = RACINE / "docs" / "cartes" / cfg["edition"] / "donnees" / "reperes.csv"
                with chemin.open(encoding="utf-8-sig", newline="") as f:
                    lieux = {r["id"]: [float(r["x_est_m"]), float(r["y_sud_m"])] for r in csv.DictReader(f)}
                for cote in ("entree", "sortie") if n < 100 else ("entree",):
                    seuil = cfg["raccords"][cote]
                    self.assertEqual(lieux[seuil["id"]], seuil["aplomb_m"])

    def test_refus_mauvaise_rotation_ou_position(self):
        depart, arrivee = lire(6), lire(7)
        for matrice in (((1, 0), (0, 1)), ((1, 0), (0, -1)), ((2, 0), (0, .5)),
                        ((1, .2), (0, 1)), ((.6, -.8), (.8, .6))):
            with self.subTest(matrice=matrice):
                haut = deepcopy(arrivee)
                haut["raccords"]["entree"]["depuis_plan_precedent"] = matrice
                with self.assertRaises(ValueError):
                    verifier_liaison(depart, haut)
        arrivee["raccords"]["entree"]["aplomb_m"][1] += .01
        with self.assertRaisesRegex(ValueError, "Aplomb"):
            verifier_liaison(depart, arrivee)

    def test_refus_archive_058_et_voisin_errone(self):
        self.assertEqual(edition(58), "058-v2")
        archive = lire(58)
        archive["edition"] = "058-v1"
        with self.assertRaisesRegex(ValueError, "Éditions"):
            verifier_liaison(lire(57), archive)
        haut = lire(8)
        haut["raccords"]["entree"]["depuis_etage"] = 6
        with self.assertRaisesRegex(ValueError, "Éditions"):
            verifier_liaison(lire(7), haut)


if __name__ == "__main__":
    unittest.main()
