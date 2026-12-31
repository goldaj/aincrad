import unittest,collections,math
from medaillons_artisanaux import disque_medaillon
class Test(unittest.TestCase):
 def test_closed_orientation(self):
  p,q=disque_medaillon(.15,.024,lobes=5,phase=1.2);occ=collections.Counter();vol=0
  for f in q:
   for a,b in zip(f,f[1:]+f[:1]):occ[(a,b)]+=1
   a=p[f[0]]
   for i in range(1,len(f)-1):
    b,c=p[f[i]],p[f[i+1]];u=[b[i]-a[i] for i in range(3)];v=[c[i]-a[i] for i in range(3)];cr=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]);self.assertGreater(math.hypot(*cr),1e-10);vol+=sum(x*y for x,y in zip(a,cr))/6
  self.assertTrue(all(occ[(b,a)]==k==1 for (a,b),k in occ.items()));self.assertGreater(vol,0)
 def test_variants(self):
  a=disque_medaillon(.1,.02,lobes=5,irreg=.04);self.assertEqual(a,disque_medaillon(.1,.02,lobes=5,irreg=.04));self.assertNotEqual(a,disque_medaillon(.1,.02,lobes=8,irreg=.04))
 def test_invalid(self):
  for k in [{'lobes':4.},{'n':32.},{'irreg':.2},{'phase':float('nan')}]:
   with self.assertRaises(ValueError):disque_medaillon(.1,.02,**k)
if __name__=='__main__':unittest.main()
