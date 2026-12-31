"""Empirical local bare Git fixture; no real repository or remote access."""
import json,subprocess,tempfile,unittest
from pathlib import Path
from review_historical_revision import propose,canonical,sha,QA_PATH,QA_CHECKS
from snapshot_exclusions import Git,REF,REG,FRAG
from apply_reconciliation import approved_proposal
K="e00028";P=FRAG+"/"+K+".json";A="jeu/art/interieurs_001/"+K+".glb";F="docs/atelier/001/"+K+".md";B="sources/plateau/E00028.blend";S="outils/plateau/interieur_e00028.py"
BR="refs/heads/dot/interieurs001-metiers-example"
class Bare(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name);self.repo=self.root/"work";self.repo.mkdir();self.origin=self.root/"origin.git"
  self.run_("init","--bare",str(self.origin),repo=self.root)
  self.run_("init");self.run_("config","user.name","fixture");self.run_("config","user.email","fixture@example.invalid");self.run_("remote","add","origin",str(self.origin))
  self.plan={"id":100028,"format":"aincrad.interieur/1"}
  self.write(P,canonical(self.plan));self.write(A,b"old");self.write(F,b"old fiche");self.write(B,b"blend");self.write(S,b"recipe")
  self.old=self.commit("old")
  self.write(A,b"new");self.write(F,b"new fiche");self.new=self.commit("revision")
  self.run_("push","origin",self.new+":"+BR)
  self.qa={"validations":{K.upper():{"plan_sha256":sha(canonical(self.plan)),"assets_sha256":{A:sha(b"new")},"checks":{x:True for x in QA_CHECKS},"preuve":"docs/test.md#new"}}}
  self.write(QA_PATH,canonical(self.qa));self.write("docs/test.md",b"proof");self.main=self.commit("publish QA")
  self.run_("push","origin",self.main+":refs/heads/main")
  self.registry={"schema":"aincrad.reservations/1","entries":{K:{"owner":"unassigned","status":"known_candidate","pin":self.old,"history":[{"op":"seed","pin":self.old}]}}}
  self.write(REG,canonical(self.registry));self.reg=self.commit("mock registry")
  self.run_("push","origin",self.reg+":"+REF)
 def tearDown(self):self.tmp.cleanup()
 def run_(self,*args,repo=None):
  r=subprocess.run(["git","-C",str(repo or self.repo),*args],capture_output=True,check=True)
  return r.stdout.decode().strip()
 def write(self,path,b):
  p=self.repo/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
 def commit(self,msg):
  self.run_("add","-A");self.run_("commit","-m",msg);return self.run_("rev-parse","HEAD")
 def test_real_diff_and_dry_only(self):
  g=Git(self.repo);digest,refs=g.heads();x=propose(g,K,self.reg,self.main,self.old,self.new,BR,digest,[A,F],"test QA")
  self.assertEqual(x["event"]["commits"],[self.new]);self.assertEqual(x["event"]["fiche"],F);self.assertEqual(len(x["event"]["verified_files"]),5);self.assertEqual({c["path"] for c in x["event"]["changed_paths"]},{A,F})
  self.assertEqual(g.heads(),(digest,refs))
  raw=canonical(x)
  with self.assertRaisesRegex(ValueError,"proposal identity mismatch"):approved_proposal(raw,sha(raw),K,self.reg,self.main,self.old,digest,"coordinateur")
 def test_real_wrong_ref(self):
  g=Git(self.repo);digest,_=g.heads()
  with self.assertRaisesRegex(ValueError,"stale refs"):propose(g,K,self.reg,self.main,self.old,self.new,BR,"0"*64,[A,F],"test QA")
if __name__=="__main__":unittest.main()
