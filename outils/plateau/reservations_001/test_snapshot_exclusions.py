import unittest, tempfile,pathlib,json,csv,hashlib
from snapshot_exclusions import load_inventory,snapshot,write_out,REF
P=pathlib.Path
class Fake:
 def __init__(self):
  self.refs={"refs/heads/main":"m","refs/heads/old-generic":"b","refs/heads/dot/interieurs001-new-e00004":"n",REF:"r"};self.calls=0;self.missing=set();self.stale=False;self.mainkeys={"e00001"};self.registry={"schema":"aincrad.reservations/1","entries":{"e00002":{"status":"released"},"e00003":{"status":"reserved"}}};self.geom_unchanged=True
 def heads(self):
  self.calls+=1
  if self.stale and self.calls>1:return "changed",dict(self.refs,other="p")
  return "fixed",self.refs.copy()
 def objects(self,p):return set(p)-self.missing
 def fragments(self,p):return self.mainkeys if p=="m"else {"e00002"}if p=="b"else set()
 def file(self,p,path):return json.dumps(self.registry if p=="r"else {"lieux":{}}).encode()
 def run(self,*a):return (b"same"if self.geom_unchanged else a[-1].encode())
class Test(unittest.TestCase):
 def setUp(self):self.inv={f"e{i:05d}"for i in range(1,6)};self.s={"source_commit":"base","inventory_sha256":"x"}
 def test_union(self):
  i,b,r=snapshot(Fake(),self.inv,self.s);self.assertEqual(b,["e00001","e00002","e00003","e00004"]);self.assertEqual(r["unregistered_branch_keys"],["e00004"]);self.assertNotIn("e00005",b);self.assertEqual(r["published_blocked_keys"],["e00001","e00002","e00004"]);self.assertNotIn("e00003",r["published_blocked_keys"])
 def test_stale(self):
  x=Fake();x.stale=True
  with self.assertRaisesRegex(ValueError,"advanced"):snapshot(x,self.inv,self.s)
 def test_missing(self):
  x=Fake();x.missing={"b"}
  with self.assertRaisesRegex(ValueError,"missing"):snapshot(x,self.inv,self.s)
 def test_geometry(self):
  x=Fake();x.geom_unchanged=False
  with self.assertRaisesRegex(ValueError,"geometry"):snapshot(x,self.inv,self.s)
 def test_main_scope(self):
  x=Fake();x.mainkeys={"e99999"}
  with self.assertRaisesRegex(ValueError,"outside"):snapshot(x,self.inv,self.s)
 def test_registry_scope(self):
  x=Fake();x.registry["entries"]["e99999"]={"status":"reserved"}
  with self.assertRaisesRegex(ValueError,"registry outside"):snapshot(x,self.inv,self.s)
 def test_absence(self):
  x=Fake();del x.refs[REF]
  with self.assertRaisesRegex(ValueError,"absent"):snapshot(x,self.inv,self.s)
 def test_inventory(self):
  with tempfile.TemporaryDirectory()as t:
   r=P(t);p=r/"inventory.csv";s=r/"summary.json";p.write_text("origin,status\nE00001,a_faire\nE00002,a_faire\n");h=lambda v:hashlib.sha256(v).hexdigest();digest=h(b"E00001\nE00002\n");d={"inventory_sha256":h(p.read_bytes()),"baseline_origins_sha256":digest,"scope_candidates":2,"existing_exclusions":{}};s.write_text(json.dumps(d));self.assertEqual(load_inventory(p,s,2,digest,{})[0],{"e00001","e00002"})
   p.write_text("origin,status\nE00001,a_faire\nE00001,a_faire\n");d["inventory_sha256"]=h(p.read_bytes());s.write_text(json.dumps(d))
   with self.assertRaisesRegex(ValueError,"duplicate"):load_inventory(p,s,2,digest,{})
 def test_output(self):
  with tempfile.TemporaryDirectory()as t:
   p=P(t)/"new";write_out(p,["e00001"],["e00001"],{"published_blocked_keys":[]});self.assertEqual(json.loads((p/"published-blocked-keys.json").read_text()),[]);self.assertEqual(json.loads((p/"blocked-keys.json").read_text()),["e00001"])
   with self.assertRaises(FileExistsError):write_out(p,[],[],{})
if __name__=="__main__":unittest.main()
