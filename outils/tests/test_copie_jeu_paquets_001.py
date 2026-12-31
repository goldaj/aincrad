"""Tests sans Godot du constructeur de fixture et manifeste sidecar."""
from pathlib import Path
import json
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"plateau"))
import copie_jeu_paquets_001 as c

class Copie(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory();self.addCleanup(t.cleanup);self.p=Path(t.name)
        self.repo=self.p/"repo";self.src=self.repo/"jeu";self.out=self.p/"snapshot"
        for d in ("art/interieurs_001","audio","monde/interieurs_001_additions","plateau","interface","rendu",".godot/imported"):
            (self.src/d).mkdir(parents=True,exist_ok=True)
        for nom in ("art/interieurs_001/e00003.glb","art/interieurs_001/e00003.glb.import","art/interieurs_001/e00003_series.glb", ".godot/imported/e00003.glb-abcd.scn", ".godot/imported/e00003.glb-abcd.md5", "monde/interieurs_001_additions/e00003.json","art/interieurs_001/e00004.glb","plateau/interieurs_001.gd"):
            (self.src/nom).write_text(nom)

    def test_exclusion_unique_et_plan_garde(self):
        with patch.object(c,"etat",return_value="commit"):
            r=c.copie(self.repo,self.out,["e00003"])
        d=self.out/"jeu"
        self.assertTrue(r["compatible"])
        self.assertFalse((d/"art/interieurs_001/e00003.glb").exists())
        self.assertFalse((d/".godot/imported/e00003.glb-abcd.scn").exists())
        self.assertTrue((d/"monde/interieurs_001_additions/e00003.json").is_file())
        self.assertTrue((d/"art/interieurs_001/e00004.glb").is_file())
        self.assertTrue((self.src/"art/interieurs_001/e00003.glb").is_file())

    def test_refus_source_changee(self):
        with patch.object(c,"etat",side_effect=["avant","apres"]):
            with self.assertRaisesRegex(ValueError,"changée"):
                c.copie(self.repo,self.out,["e00003"])
        self.assertFalse(json.loads((self.out/"snapshot.json").read_bytes())["compatible"])

    def test_refus_destination_dans_depot(self):
        with self.assertRaisesRegex(ValueError,"hors dépôt"):
            c.copie(self.repo,self.repo/"test",["e00003"])

if __name__=="__main__":unittest.main()
