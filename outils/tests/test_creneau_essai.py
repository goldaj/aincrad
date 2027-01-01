"""Les essais graphiques et sans écran partagent le même budget du poste."""
from pathlib import Path
import os
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"plateau"))
import creneau_essai as c


@unittest.skipUnless(os.name=="nt","verrous de poste Windows")
class Occupation(unittest.TestCase):
    def setUp(self):
        rep = tempfile.TemporaryDirectory()
        self.addCleanup(rep.cleanup)
        self.verrou = Path(rep.name)/"essais.lock"

    @patch.object(c,"mesures",return_value=(4096,0))
    def test_deux_places_et_sortie(self,_):
        with c.creneau(0,self.verrou) as a:
            with c.creneau(0,self.verrou) as b:
                self.assertNotEqual(a,b)
                with self.assertRaises(TimeoutError), c.creneau(0,self.verrou):
                    self.fail("trois lanceurs")
            with c.creneau(0,self.verrou) as place:
                self.assertEqual(place,b)

    def test_pression_du_poste(self):
        for etat in [(4095,0),(7500,2)]:
            with self.subTest(etat=etat),patch.object(c,"mesures",return_value=etat):
                with self.assertRaises(TimeoutError), c.creneau(0,self.verrou):
                    self.fail("lancement non différé")

    @patch.object(c,"mesures",return_value=(6000,0))
    def test_sortie_par_exception(self,_):
        with self.assertRaises(ValueError), c.creneau(0,self.verrou):
            raise ValueError("arret")
        with c.creneau(0,self.verrou) as place:
            self.assertEqual(place,1)


if __name__=="__main__":
    unittest.main()
