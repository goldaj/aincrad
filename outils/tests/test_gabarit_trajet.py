"""Des témoins synthétiques pour la lecture des volumes sur les voies en pente."""
from math import atan2
from pathlib import Path
import sys
import unittest

import numpy as np

RACINE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE / "outils" / "plateau"))
from gabarit_trajet import Degagement, intersection, transformations  # noqa: E402


class Passages(unittest.TestCase):
    def test_poincon_hors_du_chemin(self):
        controle = Degagement({"cour": [(0., 0., 0.), (0., 0., 3.)]})
        pointe = np.array([[[0., 0., 0.], [1., 0., 0.], [.5, 2., 1.]]])
        controle.objet("Flèche", pointe, [(np.diag([1., 3., 1.]), np.array([34., 6., 51.]))])
        self.assertEqual(controle.sous_dalle(12.), 12.)
        with self.assertRaisesRegex(ValueError, "Flèche"):
            controle.sous_dalle(11.9)
        self.assertFalse(controle.erreurs)

    def test_cote_apres_bascule(self):
        controle = Degagement({"cour": [(0., 0., 0.), (0., 0., 3.)]})
        t = np.array([[[0., 0., 0.], [1., 0., 0.], [0., 1., 0.]]])
        orient = np.array([[.8, .6, 0.], [-.6, .8, 0.], [0., 0., 1.]])
        controle.objet("Corbeau", t, [(orient, np.array([13., 0., 5.]))])
        self.assertAlmostEqual(controle.sous_dalle(1.), .8)

    def test_pente_dans_les_deux_sens(self):
        # Incliner, tourner puis translater un sol. Aucun sommet du triangle
        # ne se trouve dans la boîte des épaules, même quand la face la coupe.
        a, b = [5., -1., -.1], [8., .5, 3.9]
        d = Degagement({"montée": [a, b], "descente": [b, a]})
        serie = [*a, atan2(-.6, .8), 1.5, 1., 1.]
        case = {"Pierre": {"0": serie}}
        zone = {"instances": {"arches": {"0_0": case}}}
        poses = transformations({"chantiers": {"pente": zone}}, "arches")["Pierre"]
        v = np.array([[[-4., -.01, 0.], [4., -.01, 0.], [0., 1.49, 5.]]])
        for nom, h in [("AppuisSol", 0.), ("AppuisSeuil", .19), ("Marche", .19),
                       ("Poutre", 1.767), ("Toiture", 2.245)]:
            d.objet(nom, v + [0., h, 0.], poses)
        self.assertEqual(d.n, 5)
        self.assertEqual(set(d.erreurs), {(s, m) for s in ("montée", "descente")
                                          for m in ("Poutre", "AppuisSeuil")})

    def test_angle_au_dela_de_la_boite(self):
        t = np.array([[[-4., 0., -4.], [-4., 0., 4.], [4., 0., 0.]],
                      [[.8, 1.8, 2.1], [2., .8, 2.], [2., 2., .8]]])
        self.assertEqual(intersection(t, [-1.] * 3, [1.] * 3).tolist(), [0])

    def test_pas_de_trajet_vide_ou_vertical(self):
        for pts in ([], [[0, 0, 0], [0, 1, 0]], [[0, 0], [1, 1]]):
            with self.subTest(pts=pts), self.assertRaises(ValueError):
                Degagement({"voie": pts})

    def test_hauteurs_et_largeurs(self):
        t = np.array([[[.55, .4, 1.], [.6, .4, 2.], [.6, 1., 2.]]])
        sentier = {"voie": [[0., 0., 0.], [0., 0., 3.]]}
        for largeur, attendue in [(.5, False), (.65, True)]:
            d = Degagement(sentier, visible=(largeur, .13))
            d.objet("Garde", t)
            self.assertEqual(bool(d.erreurs), attendue)


if __name__ == "__main__":
    unittest.main()
