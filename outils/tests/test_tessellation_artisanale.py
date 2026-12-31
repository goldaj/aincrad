import json,hashlib,math,sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'plateau'))
import tessellation_artisanale as t
class Lot:
 def __init__(self):self.faces=[]
 def face(self,points,c,m,**kw):self.faces.append((points,c,m,kw))
def sig(a):return hashlib.sha256(json.dumps(a,sort_keys=True).encode()).hexdigest()
def overlap(a,b):
 for poly in (a,b):
  for p,q in zip(poly,poly[1:]+poly[:1]):
   x,z=q[0]-p[0],q[1]-p[1];proj=lambda v:-z*v[0]+x*v[1]
   aa=[proj(v) for v in a];bb=[proj(v) for v in b]
   if max(aa)<=min(bb)+1e-10 or max(bb)<=min(aa)+1e-10:return False
 return True
class Tesselles(unittest.TestCase):
 def test_retrait_et_volume(self):
  p=[(-.1,-.05),(.1,-.05),(.1,.05),(-.1,.05)];q=t.retrait_polygone(p,.002)
  self.assertAlmostEqual(t.aire_tesselle(q),.196*.096)
  l=Lot();r=t.poser_tesselle(l,p,0,.009,.002,'a',20);self.assertEqual(len(l.faces),10)
  from collections import Counter
  c=Counter();key=lambda v:tuple(round(x,9) for x in v)
  for pts,*_ in l.faces:
   for a,b in zip(pts,pts[1:]+pts[:1]):c[tuple(sorted((key(a),key(b))))]+=1
  self.assertTrue(all(v==2 for v in c.values()));self.assertAlmostEqual(r['height'],.009)
  with self.assertRaises(ValueError):t.retrait_polygone(p,.055)
 def test_briques(self):
  a=t.trame_briques(.9,.6,12,8,.004,decalage=True,graine=919,irr=.12)
  self.assertTrue(all(t.aire_tesselle(x['p'])>0 for x in a))
  self.assertEqual(len(a),100);self.assertTrue(all(not overlap(x['p'],y['p']) for i,x in enumerate(a) for y in a[i+1:]))
  self.assertTrue(all(abs(x)<=.45 and abs(z)<=.30 for r in a for x,z in r['p']))
  self.assertEqual(sig(a),sig(t.trame_briques(.9,.6,12,8,.004,decalage=True,graine=919,irr=.12)))
  self.assertNotEqual(sig(a),sig(t.trame_briques(.9,.6,12,8,.004,decalage=True,graine=920,irr=.12)))
  self.assertNotEqual(sig(a),sig(t.trame_briques(.9,.6,12,8,.004,decalage=False,graine=919,irr=.12)))
 def test_anneaux(self):
  a=t.trame_rayonnante([.05,.14,.23,.33,.43,.54],[8,12,16,24,32],.004)
  self.assertEqual(len(a),92);self.assertTrue(all(not overlap(x['p'],y['p']) for i,x in enumerate(a) for y in a[i+1:]))
  self.assertTrue(all(math.hypot(*p)<.54 for r in a for p in r['p']))
  self.assertTrue(all(t.retrait_polygone(r['p'],.0015) for r in a))
  self.assertNotEqual(sig(a),sig(t.trame_rayonnante([.05,.14,.23,.33,.43,.54],[8,12,16,24,32],.004,decalage=False)))
  with self.assertRaises(ValueError):t.trame_rayonnante([.1,.101],[8],.004)
if __name__=='__main__':unittest.main()
