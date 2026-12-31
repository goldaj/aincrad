import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'plateau'))
import unittest
from finaliser_maison_001 import review_isolated_ok,french_date,check_isolated_scope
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
 def test_initial_explicit_mode(self):
  phrase='Verdict artistique indépendant : favorable sur le contrôle isolé initial.'
  self.assertTrue(review_isolated_ok(phrase,'initial'))
  self.assertFalse(review_isolated_ok(phrase,'rejeu'))
  self.assertFalse(review_isolated_ok(phrase+'\nVerdict artistique indépendant : favorable sur le rejeu isolé.','initial'))
  self.assertFalse(review_isolated_ok('Verdict artistique indépendant : favorable sur le rejeu isolé.','initial'))
 def test_initial_unambiguous(self):
  phrase='Verdict artistique ind\u00e9pendant : favorable sur le contr\u00f4le isol\u00e9 initial'
  for suffix in ('','.','  '): self.assertTrue(review_isolated_ok(phrase+suffix,'initial'))
  for suffix in (' mais r\u00e9serve','; toutefois','.',):
   if suffix=='.': continue
   self.assertFalse(review_isolated_ok(phrase+suffix,'initial'))
  self.assertFalse(review_isolated_ok(phrase+', sans autre preuve','initial'))
 def test_initial_scope_and_no_batch_comparison(self):
  plan={'cles':['e00001'],'phases':[{'cle':'e00001'} for _ in range(4)]};report={'maisons':{'e00001':{}}}
  check_isolated_scope(plan,report,'e00001','initial')
  with self.assertRaisesRegex(ValueError,'prétend pas'):check_isolated_scope(plan,report,'e00001','initial',Path('lot.json'))
  with self.assertRaisesRegex(ValueError,'multi-adresses'):check_isolated_scope(dict(plan,cles=['e00001','e00008']),report,'e00001','initial')
  with self.assertRaisesRegex(ValueError,'multi-adresses'):check_isolated_scope(plan,{'maisons':{'e00001':{},'e00008':{}}},'e00001','rejeu')
  with self.assertRaisesRegex(ValueError,'multi-adresses'):check_isolated_scope(dict(plan,phases=plan['phases']+[{'cle':'e00008'}]),report,'e00001','initial')
 def test_date(self):
  self.assertEqual(french_date('2026-12-31T12:00:00+00:00'),'31 d\u00e9cembre 2026')
  self.assertEqual(french_date('2027-01-01T12:00:00+00:00'),'1 janvier 2027')
if __name__=='__main__':unittest.main(verbosity=2)