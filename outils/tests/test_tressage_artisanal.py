import unittest,sys,math,json,hashlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'plateau'))
import tressage_artisanal as t
class Lot:
 def __init__(self):self.faces=[]
 def face(self,p,ton,mat,**kw):self.faces.append((p,kw))
def sig(a):return hashlib.sha256(json.dumps(a,sort_keys=True).encode()).hexdigest()
class TestVannerie(unittest.TestCase):
 def test_tube(self):
  from collections import Counter
  for closed in [False,True]:
   p=[(math.cos(math.tau*i/32),0,math.sin(math.tau*i/32)) for i in range(32)] if closed else [(0,0,0),(.5,0,0),(1,0,0)]
   m=Lot();r=t.tige_tressee(m,p,.02,'c',2,n=8,fermee=closed);self.assertEqual(len(m.faces),r['faces']);count=Counter();key=lambda v:tuple(round(x,10) for x in v)
   for face,kw in m.faces:
    for a,b in zip(face,face[1:]+face[:1]):count[tuple(sorted((key(a),key(b))))]+=1
    if 'normales' in kw:
     for n in kw['normales']:self.assertAlmostEqual(math.sqrt(sum(x*x for x in n)),1)
     a,b,c=face[:3];cross=t._tr_cross(t._tr_sub(b,a),t._tr_sub(c,a));self.assertGreater(sum(x*y for x,y in zip(cross,kw['normales'][0])),0)
   self.assertTrue(all(v==2 for v in count.values()))
 def test_croisements(self):
  profil=[(.03,.20,.14),(.19,.28,.21),(.39,.30,.23)];q=t.trame_vannerie(profil,16,10,.008,.006)
  self.assertEqual(len(q['montants']),16);self.assertEqual(len(q['rangs']),10)
  for j,row in enumerate(q['rangs']):
   for i in range(16):
    p=row[i*q['segments']];a=math.tau*i/16;rx,rz=t.profils_vannerie(profil,p[1]);s=(rx*math.cos(a),p[1],rz*math.sin(a));d=t._tr_sub(p,s);self.assertAlmostEqual(math.dist(p,s),.014);self.assertGreater((d[0]*math.cos(a)+d[2]*math.sin(a))*(-1)**(i+j),0)
  self.assertEqual(sig(q),sig(t.trame_vannerie(profil,16,10,.008,.006)));self.assertNotEqual(sig(q),sig(t.trame_vannerie(profil,20,10,.008,.006)))
  with self.assertRaises(ValueError):t.trame_vannerie(profil,15,10,.008,.006)
  with self.assertRaises(ValueError):t.trame_vannerie(profil,16,40,.008,.006)
 def test_variantes(self):
  opts=[([(.02,.13,.11),(.18,.22,.15),(.32,.23,.17)],12,8),([(.02,.21,.17),(.35,.25,.19),(.52,.27,.20)],20,14),([(.02,.30,.14),(.09,.40,.22),(.19,.42,.24)],24,6)];signatures=[]
  for p,n,k in opts:
   m=Lot();self.assertEqual(t.poser_vannerie(m,p,n,k,.007,.006,['a','b','c'],2),len(m.faces));signatures.append(sig(m.faces))
  self.assertEqual(len(set(signatures)),3)
if __name__=='__main__':unittest.main()
