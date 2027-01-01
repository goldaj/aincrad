"""Les deux bords d'une semelle, ses points intérieurs et un rejet explicite."""
from math import pi
from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"plateau"))
from assise_sol import Appui,assise_sol


class Profil(unittest.TestCase):
    def test_horizontal(self):
        p=assise_sol(lambda x,z:3.,100.,-11.,.7,4.,4.,fondation=.23,enfouissement=.1)
        self.assertEqual(p,Appui(3.,3.,3.,9))

    def test_accepter_dans_le_sens_des_courbes(self):
        def poser(angle):
            return assise_sol(lambda x,z:.25*x,8.,6.,angle,8.,2.,fondation=.50,enfouissement=.23)
        self.assertIsNone(poser(0.))
        p=poser(pi/2.)
        self.assertAlmostEqual(p.y,2.02)
        self.assertLessEqual(p.y-.50,p.bas-.03)
        self.assertAlmostEqual(p.haut-p.y,.23)

    def test_ne_pas_laisser_un_coin_en_l_air(self):
        p=assise_sol(lambda x,z:min(x,0.),0.,0.,.0,2.,2.,fondation=.64,enfouissement=.45)
        self.assertAlmostEqual(p.y,-.39)
        self.assertAlmostEqual(p.bas-p.y+.64,.03)

    def test_bosse_en_plein_milieu_de_travee(self):
        def cote(x,z): return 1. if x==2. and z==.0 else .0
        self.assertIsNone(assise_sol(cote,0.,0.,0.,8.,4.,fondation=.45,enfouissement=.24,pas=2.))

    def test_faille_de_terrain(self):
        def faille(x,z): return float("nan") if x>1. else 2.
        with self.assertRaises(ValueError):
            assise_sol(faille,0.,0.,0.,8.,4.,fondation=.45,enfouissement=.24)


if __name__=="__main__": unittest.main()
