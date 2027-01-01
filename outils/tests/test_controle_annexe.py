from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"plateau"))
from secteurs_plan import Boites
from controle_annexe import cellules,verifier_annexe


class Annexe(unittest.TestCase):
    def setUp(self):
        dossier=tempfile.TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        self.nom=Path(dossier.name)/"essai.bin"
        self.modeles={"places":{"Poteau","Cadran"}}
        b=Boites()
        for x in (-76.01,-76.,-1.,76.):
            for m in sorted(self.modeles["places"]):
                b.placer("places",m,x,19.,-8.,0.,1.321)
        b.ecrire(self.nom)

    def test_limites_negatives(self):
        self.assertEqual({cle for cle,_ in cellules(self.nom)},{"-1_-1","-2_-1","1_-1"})
        utilises=set()
        self.assertEqual(verifier_annexe(self.nom,self.modeles,utilises),(3,8))
        self.assertEqual(utilises,{"places"})

    def test_pas_de_pose_sans_modele(self):
        with self.assertRaisesRegex(ValueError,"Cadran"):
            verifier_annexe(self.nom,{"places":{"Poteau"}},set())

    def test_pas_de_donnees_oubliees(self):
        with self.nom.open("ab") as f: f.write(b"x")
        with self.assertRaisesRegex(ValueError,"non référencée"):
            verifier_annexe(self.nom,self.modeles,set())


if __name__=="__main__": unittest.main()
