"""Contrôles analytiques sans Blender ni maillage de jeu."""
import unittest
from math import inf
from assise_vegetale import assise


class TestAssise(unittest.TestCase):
    def test_plat(self):
        self.assertAlmostEqual(assise(lambda x,z:3.,5.,6.,[(2.,-.3)]),2.968)

    def test_pente_transverse(self):
        terrain=lambda x,z:35.+(z-10.)*.75
        self.assertAlmostEqual(assise(terrain,8.,10.,[(1.,.1),(2.,-.15)],2.,marge=.0),32.3)

    def test_anneau_interieur(self):
        terrain=lambda x,z:10.+(x*x+z*z-1.)**2
        self.assertAlmostEqual(assise(terrain,0.,0.,[(1.,.16),(3.,-.3)],marge=.02),9.82)

    def test_trou_du_maillage(self):
        with self.assertRaises(ValueError):
            assise(lambda x,z:0. if x>=0. else -inf,0.,0.,[(2.,-.1)])

    def test_modele_vide(self):
        with self.assertRaises(ValueError):
            assise(lambda x,z:0.,0.,0.,[])


if __name__=="__main__":
    unittest.main()
