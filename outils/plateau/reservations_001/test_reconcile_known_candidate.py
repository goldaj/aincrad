import unittest,json
from reconcile_known_candidate import plan_reconcile,canonical,sha,QA_PATH
from snapshot_exclusions import REF,REG,FRAG
M="a"*40;R="b"*40;C="c"*40;key="e00001";asset="jeu/art/interieurs_001/e00001.glb";plan=FRAG+"/e00001.json"
class Fake:
 def __init__(self):
  self.refs={"refs/heads/main":M,REF:R};self.calls=0;self.stale=False;self.d={"schema":"aincrad.reservations/1","entries":{key:{"owner":"unassigned","status":"known_candidate","pin":C,"history":[{"op":"seed","pin":C}]}}};self.p={"id":100001,"format":"aincrad.interieur/1"};self.q={"validations":{"E00001":{"plan_sha256":sha(canonical(self.p)),"checks":{x:True for x in ["assets_graphiques","collisions","entree_sortie_E","carte","regression"]},"assets_sha256":{asset:sha(b"asset")},"preuve":"docs/test.md#proof"}}};self.plan_mismatch=False;self.asset_mismatch=False
 def heads(self):
  self.calls+=1
  if self.stale and self.calls>1:return "changed",self.refs|{"x":"p"}
  return "fixed",self.refs
 def objects(self,p):return set(p)
 def file(self,p,n):
  if n==REG:return json.dumps(self.d).encode()
  if n==QA_PATH:return json.dumps(self.q).encode()
  if n==plan:return json.dumps(self.p|({"x":1}if p==C and self.plan_mismatch else {})).encode()
  if n==asset:return b"other"if p==C and self.asset_mismatch else b"asset"
  if n=="docs/test.md":return b"proof"
  raise ValueError(n)
 def run_review(self):return plan_reconcile(self,key,R,M,C,"coordinateur","QA exact review")
class T(unittest.TestCase):
 def test_dry(self):
  g=Fake();d=g.run_review();self.assertTrue(d["dry_run_only"]);self.assertEqual(d["proposed_registry"]["entries"][key]["status"],"merged");self.assertEqual(g.d["entries"][key]["status"],"known_candidate");self.assertEqual(d["event"]["prior_candidate_pin"],C)
 def test_owner(self):
  g=Fake();g.d["entries"][key]["owner"]="other"
  with self.assertRaisesRegex(ValueError,"known_candidate"):g.run_review()
 def test_plan(self):
  g=Fake();g.plan_mismatch=True
  with self.assertRaisesRegex(ValueError,"plan differ"):g.run_review()
 def test_asset(self):
  g=Fake();g.asset_mismatch=True
  with self.assertRaisesRegex(ValueError,"asset differ"):g.run_review()
 def test_qa(self):
  g=Fake();g.q["validations"]["E00001"]["checks"]["assets_graphiques"]=False
  with self.assertRaisesRegex(ValueError,"QA record"):g.run_review()
 def test_qa_hash(self):
  g=Fake();g.q["validations"]["E00001"]["assets_sha256"][asset]="0"*64
  with self.assertRaisesRegex(ValueError,"QA asset hash"):g.run_review()
 def test_stale(self):
  g=Fake();g.stale=True
  with self.assertRaisesRegex(ValueError,"advanced"):g.run_review()
 def test_proof(self):
  g=Fake();g.q["validations"]["E00001"]["preuve"]="docs/../other"
  with self.assertRaisesRegex(ValueError,"evidence"):g.run_review()
if __name__=="__main__":unittest.main()
