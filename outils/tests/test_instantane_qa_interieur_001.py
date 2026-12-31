import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'plateau'))
from pathlib import Path
from types import SimpleNamespace
import copy,unittest
from instantane_qa_interieur_001 import construire
class Snapshot(unittest.TestCase):
 def setUp(self):
  self.key='e00010';self.plan={'format':'test','commit':'a'*40,'cles':[self.key,'e00011'],'phases':[{'cle':self.key,'phase':x} for x in ['geometrie','marche','jour','soir']]};self.calls=0
  self.results={x:{'phase':x,'statut':'technique_ok','ecarts':0,'controles':2,'recu':{'commit':self.plan['commit']},'images':{}} for x in ['geometrie','marche','jour','soir']}
  def comparer(*a,**k):self.calls+=1
  self.b=SimpleNamespace(FORMAT='test',lire=lambda p:self.plan,comparer=comparer,bilan_phase=lambda q,p:self.results[p['phase']],utc=lambda:'test')
 def check(self):return construire(self.b,Path('test'),self.key)
 def test_green(self):
  r=self.check();self.assertEqual(list(r['maisons']),[self.key]);self.assertEqual(r['maisons'][self.key]['controles'],8);self.assertEqual(self.calls,2);self.assertFalse(r['fusion_autorisee'])
 def test_missing_phase(self):self.plan['phases'].pop();self.assertRaises(ValueError,self.check)
 def test_failed_phase(self):self.results['jour']['ecarts']=1;self.assertRaises(ValueError,self.check)
 def test_wrong_receipt(self):self.results['jour']['recu']['commit']='b'*40;self.assertRaises(ValueError,self.check)
 def test_altered_after(self):
  def compare(*a,**k):
   self.calls+=1
   if self.calls==2:raise ValueError('diff')
  self.b.comparer=compare;self.assertRaises(ValueError,self.check)
if __name__=='__main__':unittest.main(verbosity=2)
