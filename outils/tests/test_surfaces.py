"""Contrôles des maillages de l'atelier sur de petites surfaces en mémoire."""

from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "plateau"))
import surfaces


class Surfaces(unittest.TestCase):
    def setUp(self):
        self.pts = np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0], [-0., 0, 0], [1, 0, 0]], dtype="f4")
        self.banque = Path("exemple.glb")

    def bilan(self, triangles):
        tri = np.asarray(triangles, dtype="u2").reshape(-1, 3)
        with patch.object(surfaces, "surfaces", return_value=[("Arche", self.pts, tri, None)]):
            return surfaces.bilan_surfaces(self.banque)

    def test_faces_de_contact_opposees(self):
        self.assertEqual(self.bilan([[0, 1, 2], [3, 2, 4]]), (1, 2))

    def test_couture_et_origine_decalee(self):
        tri = np.array([[0, 1, 2], [4, 2, 3], [2, 0, 1], [1, 0, 2]])
        self.assertEqual(surfaces.faces_reprises(self.pts, tri), 2)
        with self.assertRaisesRegex(ValueError, r"2 faces superposées dans Arche · triangle 0, centre XYZ \(0\.3333, 0\.3333, 0\.0000\)"):
            self.bilan(tri)

    def test_triangle_ecrase(self):
        with self.assertRaisesRegex(ValueError, "écrasé dans Arche · triangle 1"):
            self.bilan([[0, 1, 2], [3, 4, 1]])

    def test_surface_vide(self):
        with self.assertRaisesRegex(ValueError, "surface vide"):
            self.bilan([])

    def test_aucun_maillage(self):
        with patch.object(surfaces, "surfaces", return_value=[]):
            with self.assertRaisesRegex(ValueError, "aucune surface"):
                surfaces.verifier_surfaces(self.banque)

    def test_coordonnees_non_finies(self):
        self.pts[4, 0] = np.nan
        with self.assertRaisesRegex(ValueError, "triangle 0"):
            self.bilan([[3, 4, 2]])


if __name__ == "__main__":
    unittest.main()
