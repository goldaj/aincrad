"""Marche, paliers et arrivée du cadran, sans Blender."""
from math import hypot
import unittest

from jour_carre import JourCarre
from rovia_cadran_plan import VIS, FUT, HAUT, axes, poste


class Escalier(unittest.TestCase):
    def test_arrivee(self):
        points=list(VIS.parcours(*FUT))
        self.assertEqual(len(points),4*VIS.tours*3+1)
        self.assertEqual(points[0][::2],points[-1][::2])
        self.assertEqual(points[-1][1],HAUT)
        self.assertEqual(dict(axes())["cadran"][-1],poste()[3])

    def test_surfaces(self):
        points=list(VIS.parcours(*FUT))
        for i,((x,y,z),(a,b,c)) in enumerate(zip(points,points[1:])):
            longueur=hypot(a-x,c-z)
            if i%3==1:
                self.assertAlmostEqual(longueur,VIS.giron*VIS.marches)
                self.assertAlmostEqual(b-y,VIS.levee)
                self.assertLess((b-y)/hypot(longueur,b-y),.386)
            else:
                self.assertEqual(y,b)
                self.assertGreaterEqual(longueur,VIS.largeur/2.)
        for a,b in zip(points,points[12:]):
            self.assertEqual(a[::2],b[::2])
            self.assertGreater(b[1]-a[1]-.466,2.079)

    def test_virages(self):
        for args in [(3.,.5,2.,12,.15,3),(3.,3.,1.,12,.15,1),(3.,1.,1.,10,.15,0)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                JourCarre(*args)


if __name__=="__main__":
    unittest.main()
