"""Témoins de mesure sans lancer Godot; le compte rendu du prototype reste séparé."""
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
import subprocess

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"plateau"))
import mesurer_stockage_interieurs_001 as m

class Stockage(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory();self.addCleanup(temp.cleanup);self.p=Path(temp.name)

    def test_microprojet_ne_remplace_pas_un_autre(self):
        p=self.p/"neuf";m.microprojet(p)
        self.assertIn('renderer/rendering_method="mobile"',(p/"project.godot").read_text())
        self.assertIn('[node name="Temoin" type="Node3D"]',(p/"temoin.tscn").read_text())
        self.assertIn('export_filter="all_resources"',(p/"export_presets.cfg").read_text())
        with self.assertRaises(FileExistsError):m.microprojet(p)

    def test_copie_verifie_octets(self):
        f=self.p/"original";f.write_bytes(b"prototype")
        dest=self.p/"destination"/"clone"
        self.assertEqual(m.copier(f,dest),m.fiche(f))
        self.assertEqual(dest.read_bytes(),b"prototype")
        self.assertEqual(m.fiche(f)["octets"],9)

    def test_erreur_moteur_meme_code_zero_refusee(self):
        rep=self.p/"projet";rep.mkdir()
        p=subprocess.CompletedProcess([],0,b"ERROR: invalid import",b"")
        with patch.object(m.subprocess,"run",return_value=p):
            with self.assertRaisesRegex(ValueError,"refusé"):
                m.commande(self.p/"Godot.exe",rep,self.p/"preuves","froid",["--editor","--import"])
        self.assertTrue((self.p/"preuves/froid.json").is_file())

    def test_commande_headless_isolee(self):
        rep=self.p/"projet";rep.mkdir();preuves=self.p/"preuves"
        p=subprocess.CompletedProcess([],0,b"ok",b"")
        with patch.object(m.subprocess,"run",return_value=p) as outil:
            r=m.commande(self.p/"Godot.exe",rep,preuves,"froid",["--editor","--import"])
        argv=outil.call_args.args[0]; env=outil.call_args.kwargs["env"]
        self.assertIn("--headless",argv);self.assertNotIn("--windowed",argv)
        self.assertEqual(env["APPDATA"],str(preuves/"APPDATA"))
        self.assertEqual(r["code"],0)
        self.assertTrue(r["stdout"]["sha256"])

if __name__=="__main__":unittest.main()
