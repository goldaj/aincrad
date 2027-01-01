"""Coupe sur une pente à 60 % et garde-fous avant de produire le maillage."""
import unittest
from relief_jeu import Relief
from restanques import profil


class Pente(Relief):
    def __init__(self): pass
    def hauteur(self,x,z): return .6*z+.1*x


class TestTerrasse(unittest.TestCase):
    def test_pied_et_dos(self):
        t=Pente()
        q=profil(t,(0.,0.),(3.,0.),26.,12.,3.,fruit=.16)
        self.assertAlmostEqual(q[-1].x,26.)
        for s in q:
            self.assertGreater(t.hauteur(s.x,s.z+s.profondeur),12.)
            self.assertLess(s.pied,t.hauteur(s.x,s.z-(12.-s.pied)*.16)-.36)
        self.assertAlmostEqual(t.hauteur(q[6].x,q[6].z),10.2,places=3)
        self.assertGreater(t.hauteur(q[0].x,q[0].z),11.9)

    def test_verifier_le_versant(self):
        for axe in [(-1.,0.),(.0,.0)]:
            with self.assertRaises(ValueError):
                profil(Pente(),(0.,0.),axe,26.,12.,3.)
        with self.assertRaises(ValueError):
            profil(Pente(),(0.,0.),(1.,0.),26.,12.,3.,portee=15.)


if __name__=="__main__":
    unittest.main()
