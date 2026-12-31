import unittest,tempfile,pathlib,json,math
from preflight_cpu_manifest import *
class Checks(unittest.TestCase):
 def test_arrival(self):
  r=arrival({'accueil':2.04,'orientation_accueil':1.473038195781})
  self.assertEqual(r[:3],[0.,1.752,-2.04]); self.assertAlmostEqual(r[3],-4.970395992293133)
 def test_turn(self):
  r=arrival({'accueil':1.71,'orientation_accueil':-1.47,'regard':-.11})
  self.assertAlmostEqual(r[3],4.944555622335141);self.assertAlmostEqual(r[4],1.203108495814126)
 def test_tag(self):self.assertTrue(safe_tag('e00013-after'));self.assertFalse(safe_tag('../x'))
 def test_source(self):
  with tempfile.TemporaryDirectory() as t:
   root=P(t);g=root/'g.glb';g.write_bytes(b'fake');p=root/'p.json';p.write_text(json.dumps({'format':'aincrad.interieur/1','id':100013,'vues':{}}))
   e={'tag':'e00013','commit':'a'*40,'glb':'g.glb','plan':'p.json','glb_sha256':sha(g),'plan_sha256':sha(p),'id':100013,'views':{'arrivee':'arrival'}}
   self.assertEqual(verify_entry(root,e)[0],g)
   e['glb_sha256']='0'*64
   with self.assertRaises(ValueError):verify_entry(root,e)
   with self.assertRaises(ValueError):under(root,'../test')
if __name__=='__main__':unittest.main()
