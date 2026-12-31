import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'plateau'))
import unittest
from finaliser_maison_001 import review_isolated_ok,french_date
class Finalizer(unittest.TestCase):
 def test_positive(self):
  self.assertTrue(review_isolated_ok('Titre\nVerdict artistique ind\u00e9pendant : favorable sur le rejeu isol\u00e9, sans validation utilisateur pr\u00e9sum\u00e9e.'))
 def test_negative(self):
  for x in ('d\u00e9favorable','non favorable','r\u00e9serve','refus'):
   self.assertFalse(review_isolated_ok('Verdict artistique ind\u00e9pendant : '+x+' sur le rejeu isol\u00e9.'))
 def test_old_batch(self):
  self.assertFalse(review_isolated_ok('Verdict artistique ind\u00e9pendant : favorable sur le lot03.'))
 def test_two_verdicts(self):
  self.assertFalse(review_isolated_ok('Verdict artistique ind\u00e9pendant : favorable sur le rejeu isol\u00e9.\nVerdict artistique ind\u00e9pendant : d\u00e9favorable.'))
 def test_incidental_favorable(self):
  self.assertFalse(review_isolated_ok('Technique favorable mais r\u00e9serve art.'))
 def test_date(self):
  self.assertEqual(french_date('2026-12-31T12:00:00+00:00'),'31 d\u00e9cembre 2026')
  self.assertEqual(french_date('2027-01-01T12:00:00+00:00'),'1 janvier 2027')
if __name__=='__main__':unittest.main(verbosity=2)