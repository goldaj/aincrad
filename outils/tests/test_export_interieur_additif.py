"""Tests neutres des contrats du lanceur additif, sans Blender."""
import importlib.util
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest

P=Path(__file__).resolve().parents[1]/"plateau"/"export_interieur_additif.py"
spec=importlib.util.spec_from_file_location("additif",P)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

class Contrat(unittest.TestCase):
    def test_identites(self):
        for cle in ("e00002","r0000","l0001"):
            self.assertEqual(m.identite(SimpleNamespace(CLE=cle,SCENE="PieceDemo"+cle.upper())), (cle,"PieceDemo"+cle.upper()))
        for cle in ("../e00001","e00000","E00002","e0002","r00002"):
            with self.assertRaises(ValueError):m.identite(SimpleNamespace(CLE=cle,SCENE="PieceDemoE00001"))
        for scene in ("../PieceDemo","C:/tmp/file","ab","nom avec espace","PieceDemoE00002"):
            with self.assertRaises(ValueError):m.identite(SimpleNamespace(CLE="e00001",SCENE=scene))
    def test_fabriques(self):
        self.assertEqual(m.construire(SimpleNamespace(construire=lambda cle: cle),"e00001"),"e00001")
        self.assertEqual(m.construire(SimpleNamespace(construit=lambda:"sans argument"),"e00001"),"sans argument")
        self.assertEqual(m.construire(SimpleNamespace(constructeur=lambda:"ancienne"),"e00001"),"ancienne")
        for a in (SimpleNamespace(),SimpleNamespace(construire=lambda x,y:None),SimpleNamespace(construit=lambda:1,constructeur=lambda:2)):
            with self.assertRaises(ValueError):m.construire(a,"e00001")
    def test_source_importee_sans_main(self):
        with TemporaryDirectory() as tmp:
            p=Path(tmp)/"recette.py";p.write_text("CLE='e00001'\nSCENE='Demo'\ndef construire(cle):return cle\nif __name__=='__main__':raise RuntimeError('main')\n",encoding="utf-8")
            self.assertEqual(m.construire(m.charger_recette(p),"e00001"),"e00001")
            with self.assertRaises(ValueError):m.charger_recette(Path(tmp))
    def test_bornes(self):
        c,d=m.bornes({"pieces":[[0,-2,6,4,0],[1,-3,4,2,3]]})
        self.assertEqual(c,(0,2,3.0));self.assertAlmostEqual(d,6*1.13)
    def test_banques(self):
        o=[SimpleNamespace(name=x) for x in ("Appuis_0","Table_0","SerieLampe_0")]
        self.assertEqual(list(m.banques_objets("e00001",o,{})),["e00001"])
        p={"mobilier":"e00001_series","series":{"SerieLampe_0":[[0,0,0,0]]}}
        self.assertEqual([x.name for x in m.banques_objets("e00001",o,p)["e00001_series"]],["SerieLampe_0"])
        for bad in ({"mobilier":"autre","series":{"SerieLampe_0":[]}},{"mobilier":"e00001_series","series":{"absent":[]}}):
            with self.assertRaises(ValueError):m.banques_objets("e00001",o,bad)
    def test_hash(self):
        with TemporaryDirectory() as tmp:
            p=Path(tmp)/"file";p.write_bytes(b"abc")
            self.assertEqual(m.empreinte(p),{"octets":3,"sha256":"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"})

if __name__=="__main__":unittest.main()
