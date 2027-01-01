"""Passage d'une ligne de coupe à plusieurs volées de marches."""
import sys
import unittest
from math import dist
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"plateau"))
from profil_volees import points,profil


class Profil(unittest.TestCase):
    def test_paliers(self):
        v = profil((3.,7.,6.),(15.,16.,22.),(12,21,17),2.7,1.5)
        self.assertEqual(len(points(v)),6)
        for a,b in zip(v,v[1:]):
            self.assertEqual(a.fin[1],b.debut[1])
            self.assertAlmostEqual(dist(a.fin,b.debut),1.5)
        for a in v:
            self.assertAlmostEqual(a.fin[1]-a.debut[1],.18*a.marches)
        self.assertEqual(v[-1].fin,(15.,16.,22.))

    def test_sous_sol(self):
        v = profil((4,9,10),(4,1,-6),48,2.)
        self.assertEqual(v[0].coupe(),[1.,9.,4.,-6.,4.,10.,2.])
        self.assertEqual(points(v)[0],(4.,9.,10.))

    def test_sans_palier(self):
        self.assertEqual(len(points(profil((1,1,1),(4,5,7),(9,9),3.2))),3)

    def test_invalide(self):
        for ligne in ((), (3,0), (4.5,), (False,), (2,1,3)):
            with self.assertRaises(ValueError):
                profil((1,1,1),(1,3,7),ligne,1.2,3.)


if __name__=="__main__":
    unittest.main()
