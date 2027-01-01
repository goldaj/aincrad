"""Sens des sections, symétrie du bau et fermeture des lignes d'eau."""
import unittest
from charpente_navale import Barque


class Formes(unittest.TestCase):
    def test_epure(self):
        for b in (Barque(9.8,2.4,1.08,.41,17,8),Barque(4.,1.4,.51,.22,9,6)):
            self.assertIn(0.,b.sections())
            self.assertEqual(len(b.sections()),b.couples)
            self.assertTrue(set(b.sections()).issubset(b.lignes(3)))
            self.assertAlmostEqual(b.point(0.,1.,1)[2]*2.,b.bau)
            self.assertAlmostEqual(b.point(0.,1.,1)[1],b.creux)
            for t in b.lignes():
                self.assertEqual(b.point(t,0.,1),b.point(t,0.,-1))
                y0=-1.
                for j in range(b.virures+1):
                    v=j/b.virures
                    x,y,z=b.point(t,v,1)
                    self.assertGreater(y,y0)
                    self.assertEqual((x,y,-z),b.point(t,v,-1))
                    if abs(t)==1.: self.assertEqual(z,0.)
                    y0=y

    def test_limites(self):
        with self.assertRaises(ValueError): Barque(6.,1.3,.8,.2,8,7)
        with self.assertRaises(ValueError): Barque(6.,0.,.8,.2,9,7)
        with self.assertRaises(ValueError): Barque(6.,1.3,.8,.2,9,7).point(0.,1.01,1)


if __name__=="__main__":
    unittest.main()
