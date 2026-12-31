import unittest,math,collections
from jeux_plateaux import *
class Test(unittest.TestCase):
 def test_grid(self):
  for k in range(1,6):
   pts=grille_hexagonale(.05,k,.003);self.assertEqual(len(pts),1+3*k*(k+1))
   d=min(math.dist((p[2],p[3]),(q[2],q[3])) for i,p in enumerate(pts) for q in pts[i+1:]);self.assertAlmostEqual(d,math.sqrt(3)*.05+.003,places=12)
 def test_token(self):
  v,f=palets_origines(.03,.02,lobes=5);a=collections.Counter()
  for q in f:
   for x,y in zip(q,q[1:]+q[:1]):a[x,y]+=1
  self.assertTrue(all(k==a[y,x]==1 for (x,y),k in a.items()))
  self.assertNotEqual(v,palets_origines(.03,.02,lobes=3)[0])
 def test_domain(self):
  for k in (0,6,2.0):
   with self.assertRaises(ValueError):grille_hexagonale(.05,k,.003)
  with self.assertRaises(ValueError):palets_origines(.03,float('nan'))
if __name__=='__main__':unittest.main()
