"""Disposable local bare Git tests; no actual remote, registry, or candidate."""
import copy,hashlib,json,pathlib,subprocess,tempfile,unittest
from apply_historical_revision import apply_reviewed_revision,approved_proposal,validate_reconstructed
from review_historical_revision import propose,canonical,sha,QA_PATH,QA_CHECKS
from snapshot_exclusions import Git as AuditGit,REF,REG,FRAG
from reservations import Git as WriteGit
P=pathlib.Path
K="e00028";O="e00029";PLAN=FRAG+"/"+K+".json";ASSET="jeu/art/interieurs_001/"+K+".glb";FICHE="docs/atelier/001/"+K+".md";RECIPE="outils/plateau/interieur_"+K+".py";BLEND="sources/plateau/E00028.blend"
CREF="refs/heads/dot/interieurs001-metiers-example"
def run(repo,*a):return subprocess.check_output(["git","-c","gc.auto=0","-c","maintenance.auto=false","-C",str(repo),*a],stderr=subprocess.DEVNULL).decode().strip()
def raw(d):return (json.dumps(d,sort_keys=True,indent=2)+"\n").encode()
class Fixture:
 def __init__(self):
  self.tmp=tempfile.TemporaryDirectory();r=P(self.tmp.name);self.bare=r/"remote.git";self.bare.mkdir();run(self.bare,"init","--bare");self.repo=r/"work";self.repo.mkdir();run(self.repo,"init","-b","main");run(self.repo,"config","user.name","Synthetic Coordinator");run(self.repo,"config","user.email","coordinator@example.invalid");run(self.repo,"remote","add","origin",str(self.bare))
  self.plan={"format":"aincrad.interieur/1","id":100028}
  self.fiche=b"candidate fiche\n"
  for n,b in [(PLAN,raw(self.plan)),(ASSET,b"old synthetic glb"),(FICHE,self.fiche),(RECIPE,b"recipe"),(BLEND,b"blend")]:self.write(n,b)
  self.old=self.commit("old historical candidate");self.write(ASSET,b"new synthetic glb");self.write(FICHE,b"revised fiche\n");self.new=self.commit("candidate correction");run(self.repo,"push","origin",self.new+":"+CREF)
  self.proof="docs/plateau/essais.md#controle-e00028"
  self.append=("\n### Validation finale\n\n[Recette complète et revue indépendante](../../plateau/essais.md#controle-e00028) : 617/617.\n").encode()
  self.write(FICHE,b"revised fiche\n"+self.append)
  self.write(QA_PATH,raw({"validations":{"E00028":{"plan_sha256":sha(canonical(self.plan)),"checks":{x:True for x in QA_CHECKS},"assets_sha256":{ASSET:sha(b"new synthetic glb")},"preuve":self.proof}}}))
  self.write("docs/plateau/essais.md",b"exact proof\n");self.main=self.commit("main QA fixture");run(self.repo,"push","origin","main")
  self.writer=WriteGit(self.repo);self.audit=AuditGit(self.repo)
  self.seed={"schema":"aincrad.reservations/1","entries":{K:{"owner":"unassigned","status":"known_candidate","pin":self.old,"history":[{"op":"seed","owner":"unassigned","pin":self.old,"nonce":"1"*32}]},O:{"owner":"fixture-agent","status":"reserved","pin":None,"history":[{"op":"reserve","owner":"fixture-agent","nonce":"2"*32}]}}}
  self.reg=self.writer.make(None,self.seed);assert self.writer.publish(self.reg).returncode==0
  digest,_=self.audit.heads()
  self.d=propose(self.audit,K,self.reg,self.main,self.old,self.new,CREF,digest,[ASSET,FICHE],"exact QA fixture",finalizer_append_sha256=sha(self.append))
 def write(self,n,b):
  q=self.repo/n;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b)
 def commit(self,msg):
  run(self.repo,"add",".");run(self.repo,"commit","-m",msg);return run(self.repo,"rev-parse","HEAD")
 def close(self):self.tmp.cleanup()
 def apply(self,proposal=None,expected_sha=None,writer=None,audit=None,confirm=True,freeze=True):
  p=raw(self.d if proposal is None else proposal)
  return apply_reviewed_revision(audit or self.audit,writer or self.writer,p,expected_sha or hashlib.sha256(p).hexdigest(),K,self.reg,self.main,self.old,self.new,CREF,self.d["refs_sha256"],"coordinateur",confirm,freeze)
 def latest(self):return self.writer.read()
class RaceWriter(WriteGit):
 def __init__(self,fixture,mode):super().__init__(fixture.repo);self.f=fixture;self.mode=mode
 def add_competitor(self,parent,mutate_target=False):
  tip,d=self.read();assert tip==parent
  if mutate_target:d["entries"][K]["history"].append({"op":"unexpected","owner":"coordinateur","nonce":"3"*32})
  else:d["entries"][O]["history"].append({"op":"heartbeat","owner":"fixture-agent","nonce":"3"*32})
  c=self.make(parent,d);assert super().publish(c).returncode==0;return c
 def publish(self,c):
  if self.mode=="before":
   self.add_competitor(self.f.reg);return super().publish(c)
  if self.mode=="fail_without_send":return subprocess.CompletedProcess(args=["git","push"],returncode=1,stdout=b"",stderr=b"synthetic error")
  p=super().publish(c);assert p.returncode==0
  if self.mode=="descendant":self.add_competitor(c)
  if self.mode=="mutated_target":self.add_competitor(c,True)
  if self.mode=="other_ref":run(self.f.repo,"push","origin",self.f.main+":refs/heads/another")
  if self.mode=="raised_after_send":raise OSError("synthetic transport disconnected")
  return subprocess.CompletedProcess(args=["git","push"],returncode=1,stdout=b"",stderr=b"synthetic ambiguous")if self.mode in ("same","descendant","mutated_target")else p
class DriftBeforeCAS(WriteGit):
 def __init__(self,f):super().__init__(f.repo);self.f=f
 def make(self,parent,d):
  c=super().make(parent,d);run(self.f.repo,"push","origin",self.f.main+":refs/heads/drift-before-cas");return c
class BrokenObject(WriteGit):
 def make(self,parent,d):return super().make(None,d)
class T(unittest.TestCase):
 def setUp(self):self.f=Fixture()
 def tearDown(self):self.f.close()
 def assert_untouched(self):self.assertEqual(self.f.latest()[0],self.f.reg)
 def test_success(self):
  before=self.f.audit.heads()[1];r=self.f.apply();self.assertTrue(r["applied"]);p,d=self.f.latest();self.assertEqual(p,r["commit"]);self.assertEqual(run(self.f.repo,"rev-parse",p+"^"),self.f.reg)
  self.assertEqual(d["entries"][O],self.f.seed["entries"][O]);self.assertEqual(d["entries"][K]["status"],"known_candidate");self.assertEqual(d["entries"][K]["owner"],"unassigned");self.assertEqual(d["entries"][K]["pin"],self.f.new);self.assertEqual(d["entries"][K]["history"][:-1],self.f.seed["entries"][K]["history"]);self.assertEqual(d["entries"][K]["history"][-1],self.f.d["event"])
  after=self.f.audit.heads()[1];self.assertEqual({k:v for k,v in before.items()if k!=REF},{k:v for k,v in after.items()if k!=REF});self.assertFalse(r["other_refs_changed_after_push"])
 def test_sha(self):
  with self.assertRaisesRegex(ValueError,"SHA mismatch"):self.f.apply(expected_sha="0"*64)
  self.assert_untouched()
 def test_tamper_other(self):
  p=copy.deepcopy(self.f.d);p["proposed_registry"]["entries"][O]["status"]="released"
  with self.assertRaisesRegex(ValueError,"altered"):self.f.apply(p)
  self.assert_untouched()
 def test_tamper_old_history(self):
  p=copy.deepcopy(self.f.d);p["proposed_registry"]["entries"][K]["history"][0]["owner"]="coordinateur"
  with self.assertRaisesRegex(ValueError,"altered"):self.f.apply(p)
  self.assert_untouched()
 def test_tamper_owner_status(self):
  for field,val in [("owner","coordinateur"),("status","merged"),("pin",self.f.main)]:
   p=copy.deepcopy(self.f.d);p["proposed_registry"]["entries"][K][field]=val
   with self.assertRaisesRegex(ValueError,"altered"):self.f.apply(p)
  self.assert_untouched()
 def test_tamper_proof(self):
  p=copy.deepcopy(self.f.d);p["event"]["qa_proof"]="docs/wrong";p["proposed_registry"]["entries"][K]["history"][-1]=p["event"]
  with self.assertRaisesRegex(ValueError,"facts differ"):self.f.apply(p)
  self.assert_untouched()
 def test_tamper_extra_top_level(self):
  p=copy.deepcopy(self.f.d);p["garbage"]=True
  with self.assertRaisesRegex(ValueError,"altered"):self.f.apply(p)
  self.assert_untouched()
 def test_duplicate_nonce(self):
  p=copy.deepcopy(self.f.d);p["event"]["nonce"]="1"*32;p["proposed_registry"]["entries"][K]["history"][-1]=p["event"]
  with self.assertRaisesRegex(ValueError,"nonce already present"):self.f.apply(p)
  self.assert_untouched()
 def test_ref_drift(self):
  run(self.f.repo,"push","origin",self.f.main+":refs/heads/other")
  with self.assertRaisesRegex(ValueError,"stale"):self.f.apply()
  self.assert_untouched()
 def test_concurrent_registry(self):
  with self.assertRaisesRegex(ValueError,"CAS not verified"):self.f.apply(writer=RaceWriter(self.f,"before"))
  p,d=self.f.latest();self.assertNotEqual(p,self.f.reg);self.assertEqual(d["entries"][K],self.f.seed["entries"][K])
 def test_transport_failed_no_send(self):
  with self.assertRaisesRegex(ValueError,"CAS not verified"):self.f.apply(writer=RaceWriter(self.f,"fail_without_send"))
  self.assert_untouched()
 def test_ambiguous_same(self):
  r=self.f.apply(writer=RaceWriter(self.f,"same"));self.assertTrue(r["transport_recovered"]);self.assertEqual(r["commit"],r["verified_registry_tip"])
 def test_ambiguous_descendant(self):
  r=self.f.apply(writer=RaceWriter(self.f,"descendant"));self.assertTrue(r["transport_recovered"]);self.assertNotEqual(r["commit"],r["verified_registry_tip"]);d=self.f.latest()[1];self.assertEqual(d["entries"][K],self.f.d["proposed_registry"]["entries"][K]);self.assertEqual(len(d["entries"][O]["history"]),2)
 def test_ambiguous_raised(self):
  r=self.f.apply(writer=RaceWriter(self.f,"raised_after_send"));self.assertTrue(r["transport_recovered"]);self.assertEqual(r["commit"],r["verified_registry_tip"])
 def test_descendant_target_modified(self):
  with self.assertRaisesRegex(ValueError,"CAS not verified"):self.f.apply(writer=RaceWriter(self.f,"mutated_target"))
  _,d=self.f.latest();self.assertEqual(d["entries"][K]["pin"],self.f.new);self.assertNotEqual(d["entries"][K],self.f.d["proposed_registry"]["entries"][K])
 def test_post_other_ref(self):
  r=self.f.apply(writer=RaceWriter(self.f,"other_ref"));self.assertTrue(r["other_refs_changed_after_push"])
 def test_drift_between_commit_and_cas(self):
  with self.assertRaisesRegex(ValueError,"drift before CAS"):self.f.apply(writer=DriftBeforeCAS(self.f))
  self.assert_untouched()
 def test_bad_local_parent(self):
  with self.assertRaisesRegex(ValueError,"invalid local transaction parent"):self.f.apply(writer=BrokenObject(self.f.repo))
  self.assert_untouched()
 def test_canceled(self):
  class NoAccess:
   def __getattr__(self,n):raise AssertionError("access after cancellation")
  for confirm,freeze in ((False,True),(True,False),(False,False)):
   with self.assertRaisesRegex(ValueError,"explicit approval"):self.f.apply(writer=NoAccess(),audit=NoAccess(),confirm=confirm,freeze=freeze)
  self.assert_untouched()
class SyntheticValidation(unittest.TestCase):
 def setUp(self):
  from test_review_historical_revision import Fake,K,R,M,O,N,BR,D
  self.g=Fake();self.args=(K,R,M,O,N,BR,D,"coordinateur")
  self.d=self.g.review()
 def test_whole_regeneration(self):
  x=copy.deepcopy(self.d);fresh=self.g.review();validate_reconstructed(x,fresh,self.args[0],self.args[3],self.args[4],self.g.registry)
 def test_approval_wrong_schema(self):
  x=copy.deepcopy(self.d);x["schema"]="aincrad.coordinator-reconcile-proposal/1";b=raw(x)
  with self.assertRaisesRegex(ValueError,"identity"):approved_proposal(b,sha(b),*self.args)
 def test_duplicate_json_key(self):
  b=raw(self.d);b=b.replace(b'"dry_run_only": true',b'"dry_run_only": true, "dry_run_only": true')
  with self.assertRaisesRegex(ValueError,"duplicate JSON key"):approved_proposal(b,sha(b),*self.args)
 def test_nonce_and_date_preservation(self):
  a=copy.deepcopy(self.d);b=self.g.review();self.assertNotEqual(a["event"]["nonce"],b["event"]["nonce"]);validate_reconstructed(a,b,self.args[0],self.args[3],self.args[4],self.g.registry)
class ReceiptTests(unittest.TestCase):
 def setUp(self):self.f=Fixture()
 def tearDown(self):self.f.close()
 def test_receipt_unavailable_no_retry(self):
  class Lost(WriteGit):
   def __init__(self,f):super().__init__(f.repo);self.f=f;self.published=False
   def publish(self,c):
    p=super().publish(c);self.published=True;return p
   def read(self):
    if self.published:raise RuntimeError("synthetic read unavailable")
    return super().read()
  with self.assertRaisesRegex(ValueError,"uncertain remote receipt; do not retry"):self.f.apply(writer=Lost(self.f))
  _,d=self.f.latest();self.assertEqual(d["entries"][K]["pin"],self.f.new)
 def test_post_refs_unavailable_receipt_preserved(self):
  class LateFail(AuditGit):
   def __init__(self,f):super().__init__(f.repo);self.f=f
   def heads(self):
    d,r=super().heads()
    if r[REF]!=self.f.reg:raise ValueError("synthetic post refs unavailable")
    return d,r
  r=self.f.apply(audit=LateFail(self.f));self.assertTrue(r["applied"]);self.assertIsNone(r["other_refs_changed_after_push"]);self.assertIsNone(r["post_refs_sha256"])
 def test_actual_tree_check(self):
  class BadTree(WriteGit):
   def make(self,parent,d):return super().make(parent,{**d,"wrong":1})
  with self.assertRaisesRegex(ValueError,"invalid local transaction registry bytes"):self.f.apply(writer=BadTree(self.f.repo))
  self.assertEqual(self.f.latest()[0],self.f.reg)

if __name__=="__main__":unittest.main()
