import copy,tempfile,unittest,json
from pathlib import Path
from run_native_rays import compare,run
class T(unittest.TestCase):
 def setUp(self):
  self.rays=[{"sample":[x,y],"mesh":"m","distance_m":1.0} for y in [-.8,-.4,0,.4,.8] for x in [-.8,-.4,0,.4,.8]]
  pose=[0,1,2,3,4,5,68,0]
  self.a={"glb_sha256":"a","plan_sha256":"p","lots":1,"instances":1,"triangles":4,"views":[{"name":"v","plan_pose":pose,"rays":copy.deepcopy(self.rays)}]}
  self.b={"glb_sha256":"a","plan_sha256":"p","visible_lots":1,"visible_instances":1,"visible_triangles_instanced":4,"views":[{"name":"v","plan_pose":pose[:],"ray_diagnostic":{"rays":copy.deepcopy(self.rays)}}]}
 def test_exact(self):self.assertEqual(compare(self.a,self.b)["same_mesh_and_distance_under_tolerance"],25)
 def test_difference_preserved(self):
  self.a["views"][0]["rays"][2]["distance_m"]=1.2
  d=compare(self.a,self.b);self.assertEqual(d["same_first_mesh"],25);self.assertEqual(d["same_mesh_and_distance_under_tolerance"],24);self.assertEqual(len(d["differences"]),1)
 def test_hash(self):
  self.a["glb_sha256"]="different"
  with self.assertRaisesRegex(ValueError,"geometry/source"):compare(self.a,self.b)
 def test_pose(self):
  self.a["views"][0]["plan_pose"][0]=9
  with self.assertRaisesRegex(ValueError,"pose mismatch"):compare(self.a,self.b)
 def test_rays(self):
  self.a["views"][0]["rays"].pop()
  with self.assertRaisesRegex(ValueError,"ray count"):compare(self.a,self.b)
 def test_invalid_distance(self):
  self.a["views"][0]["rays"][0]["distance_m"]=float("nan")
  with self.assertRaisesRegex(ValueError,"invalid native/proxy"):compare(self.a,self.b)
 def test_bad_source_before_work(self):
  with tempfile.TemporaryDirectory()as d:
   p=Path(d);(p/'x.glb').write_bytes(b"x");(p/'plan.json').write_bytes(b"{}");(p/'proxy.json').write_text(json.dumps(self.b))
   with self.assertRaisesRegex(ValueError,"source hashes"):run(p/'x.glb',p/'plan.json',p/'proxy.json',p/'out')
   self.assertFalse((p/'out').exists())
if __name__=="__main__":unittest.main()
