"""Témoins de complétude panel et vérification de sources, sans GPU/moteur."""
from pathlib import Path
import sys
import tempfile
import unittest
import hashlib
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"plateau"))
import mesurer_montages_paquets_001 as m
import preparer_panel_reel_001 as p
class Panel(unittest.TestCase):
    def test_complet(self):
        r={"evenements":[{"cle":k,"etape":e} for k in ("a","b") for e in ("avant_montage","montage","charge","libere")]}
        m.aggreger_panel(r,["a","b"]);self.assertTrue(r["panel_complet"]);self.assertEqual(r["montages_distincts"],2);self.assertEqual(r["visites_jouables"],0)
    def test_doublon_refuse(self):
        r={"evenements":[{"cle":"a","etape":"montage"},{"cle":"a","etape":"montage"},{"cle":"a","etape":"libere"}]};m.aggreger_panel(r,["a"]);self.assertFalse(r["panel_complet"])
    def test_absence_refusee(self):
        r={"evenements":[{"cle":"a","etape":"montage"}]};m.aggreger_panel(r,["a"]);self.assertFalse(r["panel_complet"])
    def test_sha_mismatch(self):
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/"source";f.write_bytes(b"abc");self.assertEqual(p.verifier_source(str(f),hashlib.sha256(b"abc").hexdigest()),f.resolve())
            with self.assertRaisesRegex(ValueError,"différente"):p.verifier_source(str(f),"0"*64)
if __name__=="__main__":unittest.main()
