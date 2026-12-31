import unittest,collections,math
from botanique_artisanale import petale_maillage
class Test(unittest.TestCase):
 def test_closed_and_oriented(self):
  p,q=petale_maillage(.12,.06,.04,.003,seed=5109)
  e=collections.Counter();s=collections.Counter()
  for f in q:
   for a,b in zip(f,f[1:]+f[:1]):e[tuple(sorted((a,b)))]+=1;s[(a,b)]+=1
   a,b,c=[p[i] for i in f[:3]];u=[b[i]-a[i] for i in range(3)];v=[c[i]-a[i] for i in range(3)];cross=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]);self.assertGreater(math.hypot(*cross),1e-10)
  self.assertTrue(all(k==2 for k in e.values()));self.assertTrue(all(s[(b,a)]==k for (a,b),k in s.items()))
 def test_distinct_geometry(self):
  p,_=petale_maillage(.12,.06,.04,.003,seed=5109); self.assertEqual(p,petale_maillage(.12,.06,.04,.003,seed=5109)[0]);self.assertNotEqual(p,petale_maillage(.12,.06,.06,.003,seed=5109)[0]);self.assertNotEqual(p,petale_maillage(.12,.06,.04,.003,angle=1,seed=5109)[0])
 def test_bounds(self):
  with self.assertRaises(ValueError):petale_maillage(.12,.06,.04,.06)
if __name__=='__main__':unittest.main()
