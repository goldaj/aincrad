"""Géométrie des jets et des seuils, sans Blender."""
from math import inf, nan
import unittest

from profil_chute import jets


class Chutes(unittest.TestCase):
    def test_libre(self):
        self.assertEqual(jets(8.,2.,3.,()),[(0.,8.,0.,2.,3.,0.)])

    def test_deux_vasques(self):
        a,b,c=jets(31.,3.,4.,((18.,6.,1.5),(7.,5.,1.25)))
        self.assertEqual((a.haut,a.bas,b.bas,c.bas),(31.,18.,7.,0.))
        for amont,aval in ((a,b),(b,c)):
            self.assertEqual(amont.bas,aval.haut)
            self.assertGreater(amont.portee,0.)
            self.assertLess(amont.portee,amont.replat)
            self.assertEqual(amont.origine+amont.replat,aval.origine)
        self.assertEqual((a.largeur,b.largeur,c.largeur),(3.,4.5,3.75))
        self.assertEqual(c.origine+c.portee,15.)

    def test_rejets(self):
        for gradin in ((20.,1.,1.),(30.,4.,1.),(0.,2.,1.),(4.,0.,2.),
                       (3.,1.,-1.),(inf,2.,1.),(3.,nan,1.)):
            with self.subTest(gradin=gradin),self.assertRaises(ValueError):
                jets(20.,1.,2.,[gradin])
        with self.assertRaises(ValueError):
            jets(30.,1.,2.,[(6.,4.,1.),(7.,3.,1.)])


if __name__=="__main__":
    unittest.main()
