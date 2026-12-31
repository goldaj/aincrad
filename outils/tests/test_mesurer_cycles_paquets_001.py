"""Tests d'appariement des événements à la mémoire physique, sans processus moteur."""
from pathlib import Path
import json
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"plateau"))
import mesurer_cycles_paquets_001 as m
class Cycles(unittest.TestCase):
    def test_mesure_la_plus_proche_et_pas_de_valeur_inventee(self):
        lignes=[{"utc":10.1,"etape":"rue"},{"utc":11.0,"etape":"entree"},{"utc":100.,"etape":"sortie"}]
        texte="\n".join("CYCLE_PAQUET "+json.dumps(d) for d in lignes)
        samples=[{"utc":10.,"rss":1},{"utc":10.25,"rss":2},{"utc":11.01,"rss":3}]
        r=m.fusionner(texte,samples)
        self.assertEqual(r[0]["windows"]["rss"],1)
        self.assertEqual(r[1]["windows"]["rss"],3)
        self.assertIsNone(r[2]["windows"])
    def test_pas_mesure_sans_echantillon(self):self.assertIsNone(m.fusionner('CYCLE_PAQUET {"utc":10}',[])[0]["windows"])
if __name__=="__main__":unittest.main()
