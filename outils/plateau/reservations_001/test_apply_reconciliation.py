import copy,hashlib,json,pathlib,subprocess,tempfile,unittest
from apply_reconciliation import apply_reviewed
from reconcile_known_candidate import plan_reconcile,canonical,sha,QA_PATH
from snapshot_exclusions import Git as AuditGit,REF,REG,FRAG
from reservations import Git as WriteGit
P=pathlib.Path
K="e00001";ASSET="jeu/art/interieurs_001/"+K+".glb";PLAN=FRAG+"/"+K+".json"; OTHER="e00002"
def run(repo,*a):return subprocess.check_output(["git","-c","gc.auto=0","-c","maintenance.auto=false","-C",str(repo),*a],stderr=subprocess.DEVNULL).decode().strip()
def raw(d):return (json.dumps(d,sort_keys=True,indent=2)+"\n").encode()
class Fixture:
 def __init__(self):
  self.tmp=tempfile.TemporaryDirectory();r=P(self.tmp.name);self.bare=r/"remote.git";self.bare.mkdir();run(self.bare,"init","--bare");self.repo=r/"work";self.repo.mkdir();run(self.repo,"init","-b","main");run(self.repo,"config","user.name","Synthetic Coordinator");run(self.repo,"config","user.email","coordinator@example.invalid");run(self.repo,"remote","add","origin",str(self.bare));p={"format":"aincrad.interieur/1","id":100001}
  for n,b in [(PLAN,raw(p)),(ASSET,b"synthetic glb")]:
   q=self.repo/n;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b)
  run(self.repo,"add",".");run(self.repo,"commit","-m","candidate fixture");self.candidate=run(self.repo,"rev-parse","HEAD");run(self.repo,"push","origin",self.candidate+":refs/heads/candidate")
  q=self.repo/QA_PATH;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(raw({"validations":{"E00001":{"plan_sha256":sha(canonical(p)),"checks":{x:True for x in ["assets_graphiques","collisions","entree_sortie_E","carte","regression"]},"assets_sha256":{ASSET:sha(b"synthetic glb")},"preuve":"docs/test.md#proof"}}}));q=self.repo/"docs/test.md";q.parent.mkdir(parents=True,exist_ok=True);q.write_text("synthetic QA");run(self.repo,"add",".");run(self.repo,"commit","-m","main QA fixture");self.main=run(self.repo,"rev-parse","HEAD");run(self.repo,"push","origin","main")
  self.writer=WriteGit(self.repo);self.audit=AuditGit(self.repo);self.seed={"schema":"aincrad.reservations/1","entries":{K:{"owner":"unassigned","status":"known_candidate","pin":self.candidate,"history":[{"op":"seed","owner":"unassigned","pin":self.candidate,"nonce":"1"*32}]} ,OTHER:{"owner":"test-agent","status":"reserved","pin":None,"history":[{"op":"reserve","owner":"test-agent","nonce":"2"*32}]}}}
  self.reg=self.writer.make(None,self.seed);assert self.writer.publish(self.reg).returncode==0
  self.d=plan_reconcile(self.audit,K,self.reg,self.main,self.candidate,"coordinateur","synthetic exact QA")
 def close(self):self.tmp.cleanup()
 def apply(self,proposal=None,expected_sha=None,writer=None,confirm=True):
  p=raw(self.d if proposal is None else proposal)
  return apply_reviewed(self.audit,writer or self.writer,p,expected_sha or hashlib.sha256(p).hexdigest(),K,self.reg,self.main,self.candidate,self.d["refs_sha256"],"coordinateur",confirm)
 def latest(self):return self.writer.read()
class RaceWriter(WriteGit):
 def __init__(self,fixture,mode):super().__init__(fixture.repo);self.f=fixture;self.mode=mode
 def add_competitor(self,parent):
  tip,d=self.read();assert tip==parent;d["entries"][OTHER]["history"].append({"op":"heartbeat","owner":"test-agent","nonce":"3"*32});c=self.make(parent,d);assert super().publish(c).returncode==0;return c
 def publish(self,c):
  if self.mode=="before":
   self.add_competitor(self.f.reg);return super().publish(c)
  p=super().publish(c);assert p.returncode==0
  if self.mode=="descendant":self.add_competitor(c)
  if self.mode=="other_ref":run(self.f.repo,"push","origin",self.f.main+":refs/heads/another")
  return subprocess.CompletedProcess(args=["git","push"],returncode=1,stdout=b"",stderr=b"synthetic ambiguous")if self.mode in ("same","descendant")else p
class DriftBeforeCAS(WriteGit):
 def __init__(self,fixture):super().__init__(fixture.repo);self.f=fixture
 def make(self,parent,d):
  c=super().make(parent,d);run(self.f.repo,"push","origin",self.f.main+":refs/heads/drift-before-cas");return c
class T(unittest.TestCase):
 def setUp(self):self.f=Fixture()
 def tearDown(self):self.f.close()
 def test_success(self):
  r=self.f.apply();self.assertTrue(r["applied"]);p,d=self.f.latest();self.assertEqual(p,r["commit"]);self.assertEqual(run(self.f.repo,"rev-parse",p+"^"),self.f.reg);self.assertEqual(d["entries"][OTHER],self.f.seed["entries"][OTHER]);self.assertEqual(d["entries"][K]["status"],"merged");self.assertEqual(d["entries"][K]["history"][0],self.f.seed["entries"][K]["history"][0]);self.assertEqual(d["entries"][K]["history"][-1],self.f.d["event"])
 def test_sha(self):
  with self.assertRaisesRegex(ValueError,"SHA mismatch"):self.f.apply(expected_sha="0"*64)
  self.assertEqual(self.f.latest()[0],self.f.reg)
 def test_tamper_other(self):
  p=copy.deepcopy(self.f.d);p["proposed_registry"]["entries"][OTHER]["status"]="released"
  with self.assertRaisesRegex(ValueError,"altered"):self.f.apply(p)
  self.assertEqual(self.f.latest()[0],self.f.reg)
 def test_tamper_history(self):
  p=copy.deepcopy(self.f.d);p["proposed_registry"]["entries"][K]["history"][0]["owner"]="coordinateur"
  with self.assertRaisesRegex(ValueError,"altered"):self.f.apply(p)
  self.assertEqual(self.f.latest()[0],self.f.reg)
 def test_tamper_proof(self):
  p=copy.deepcopy(self.f.d);p["event"]["qa_proof"]="docs/wrong";p["proposed_registry"]["entries"][K]["history"][-1]=p["event"]
  with self.assertRaisesRegex(ValueError,"facts differ"):self.f.apply(p)
  self.assertEqual(self.f.latest()[0],self.f.reg)
 def test_ref_drift(self):
  run(self.f.repo,"push","origin",self.f.main+":refs/heads/other")
  with self.assertRaisesRegex(ValueError,"stale"):self.f.apply()
  self.assertEqual(self.f.latest()[0],self.f.reg)
 def test_concurrent_registry(self):
  with self.assertRaisesRegex(ValueError,"CAS not verified"):self.f.apply(writer=RaceWriter(self.f,"before"))
  p,d=self.f.latest();self.assertNotEqual(p,self.f.reg);self.assertEqual(d["entries"][K]["status"],"known_candidate");self.assertEqual(len(d["entries"][OTHER]["history"]),2)
 def test_ambiguous_same(self):
  r=self.f.apply(writer=RaceWriter(self.f,"same"));self.assertTrue(r["transport_recovered"]);self.assertEqual(r["commit"],r["verified_registry_tip"])
 def test_ambiguous_descendant(self):
  r=self.f.apply(writer=RaceWriter(self.f,"descendant"));self.assertTrue(r["transport_recovered"]);self.assertNotEqual(r["commit"],r["verified_registry_tip"]);d=self.f.latest()[1];self.assertEqual(d["entries"][K]["status"],"merged");self.assertEqual(len(d["entries"][OTHER]["history"]),2)
 def test_post_other_ref(self):
  r=self.f.apply(writer=RaceWriter(self.f,"other_ref"));self.assertTrue(r["other_refs_changed_after_push"])
 def test_drift_between_commit_and_cas(self):
  with self.assertRaisesRegex(ValueError,"drift before CAS"):self.f.apply(writer=DriftBeforeCAS(self.f))
  self.assertEqual(self.f.latest()[0],self.f.reg)
 def test_confirmation(self):
  with self.assertRaisesRegex(ValueError,"explicit"):self.f.apply(confirm=False)
  self.assertEqual(self.f.latest()[0],self.f.reg)
if __name__=="__main__":unittest.main()
