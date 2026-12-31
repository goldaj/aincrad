import unittest,sys,struct
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from inventaire_hors_cite_001 import point,exact_match,identity,stable_digest,decode
class Tests(unittest.TestCase):
 def setUp(self):self.g=(1.,0.,0.,5.,0.,2.,0.,6.,0.,0.,3.,7.,1.,1.,1.,1.)
 def test_point(self):self.assertEqual(point(self.g,1,2,3),(6.,10.,16.))
 def test_exact(self):self.assertEqual(exact_match([(0,'vallee','Tol0',self.g)],5.004,7,lambda n:n.startswith('Tol'))[0],0)
 def test_ambiguity(self):
  with self.assertRaises(ValueError):exact_match([(0,'vallee','Tol0',self.g),(1,'vallee','Tol1',self.g)],5,7,lambda n:n.startswith('Tol'))
 def test_missing(self):
  with self.assertRaises(ValueError):exact_match([(0,'vallee','Tol0',self.g)],6,7,lambda n:n.startswith('Tol'))
 def test_stability(self):
  rows=[{'origin':'E22500'},{'origin':identity('Cantons',self.g)}]
  self.assertEqual(stable_digest(rows),stable_digest(rows[::-1]))
 def test_decode(self):
  d=struct.pack('<II16f',0,1,*self.g)
  idx={'octets':len(d),'plateau':1,'secteurs':[[0,0,[[0,len(d),1]],0]],'noms':['Tol0_0'],'banques':['vallee']}
  self.assertEqual(decode(idx,d),[(0,'vallee','Tol0',self.g)])
  with self.assertRaises(ValueError):decode(idx,d+b'0')
if __name__=='__main__':unittest.main()
