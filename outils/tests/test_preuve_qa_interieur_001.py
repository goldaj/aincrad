import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'plateau'))
import copy,json,tempfile,unittest
from preuve_qa_interieur_001 import summarize,markdown,sha,valid_key
KEY="e00042"; COMMIT="a"*40
class Receipts(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.q=Path(self.tmp.name);(self.q/"etats").mkdir(); phases=[]; results=[]
  for phase in ("geometrie","marche","jour","soir"):
   base=self.q/KEY/phase;base.mkdir(parents=True);(base/"sortie.log").write_text(f"Seuil {KEY} tests, 8.25 m a pied\n");(base/"erreurs.log").write_bytes(b""); logs={n:sha(base/n) for n in ("sortie.log","erreurs.log")}; proofs=dict(logs);views={};labels=[]
   if phase in ("jour","soir"):
    labels=["arrivee"];name=f"2-{KEY}-arrivee.png";(base/"captures").mkdir();image=base/"captures"/name;image.write_bytes(b"synthetic-image-integrity-fixture");proofs["captures/"+name]=sha(image);views[name]={"sha256":sha(image),"octets":image.stat().st_size,"dimensions":[1440,810]}
   cmd=["test",phase];receipt={"commit":COMMIT,"commande":cmd,"code":0,"empreintes_verifiees":True,"preuves":proofs,"duree_s":1.0};self.write(self.q/"etats"/f"{KEY}-{phase}.json",receipt);phases.append({"cle":KEY,"phase":phase,"dossier":f"{KEY}/{phase}","captures":labels,"niveaux":[],"commande":cmd});results.append({"cle":KEY,"phase":phase,"statut":"technique_ok","controles":5,"ecarts":0,"motifs":[],"images":views,"preuves":logs,"recu":receipt})
  self.plan={"commit":COMMIT,"godot_version":"test","godot_sha256":"b"*64,"empreintes":{f"jeu/art/interieurs_001/{KEY}.glb":"c"*64,f"jeu/monde/interieurs_001_additions/{KEY}.json":"d"*64},"phases":phases};self.report={"commit":COMMIT,"provenance_verifiee":True,"maisons":{KEY:{"statut":"revue_visuelle_requise","controles":20,"images":2,"phases":results}}};self.save()
 def tearDown(self): self.tmp.cleanup()
 def write(self,p,obj): p.write_text(json.dumps(obj),encoding="utf-8")
 def save(self): self.write(self.q/"plan.json",self.plan);self.write(self.q/"rapport.json",self.report)
 def reject(self):
  with self.assertRaises((ValueError,KeyError,OSError)): summarize(self.q,KEY)
 def test_key_lengths(self):
  for key in ("e00042","l0000","r1217"): self.assertTrue(valid_key(key))
  for key in ("e0042","l00000","r12171","../e00042","E00042"): self.assertFalse(valid_key(key))
 def test_valid(self):
  d=summarize(self.q,KEY);self.assertEqual((d["controles"],d["images"]),(20,2));self.assertFalse(d["fusion_autorisee"]);self.assertIn("8.25",markdown(d));self.assertFalse(d["validation_artistique"])
 def test_explicit_partial(self):
  p=self.q/"instantane.json";self.write(p,self.report);self.assertEqual(summarize(self.q,KEY,p)["controles"],20)
 def test_changed_log(self): (self.q/KEY/"jour/sortie.log").write_text("changed");self.reject()
 def test_changed_image(self): (self.q/KEY/"soir/captures"/f"2-{KEY}-arrivee.png").write_bytes(b"tampered");self.reject()
 def test_false_total(self): self.report["maisons"][KEY]["controles"]=21;self.save();self.reject()
 def test_wrong_commit(self): self.report["commit"]="b"*40;self.save();self.reject()
 def test_duplicate_phase(self): self.plan["phases"].append(copy.deepcopy(self.plan["phases"][0]));self.save();self.reject()
 def test_missing_phase(self): self.report["maisons"][KEY]["phases"].pop();self.save();self.reject()
 def test_bad_path(self): self.plan["phases"][0]["dossier"]="..";self.save();self.reject()
 def test_changed_receipt(self): p=self.q/"etats"/f"{KEY}-jour.json";r=json.loads(p.read_text());r["code"]=1;self.write(p,r);self.reject()
 def test_false_provenance(self): self.report["provenance_verifiee"]=False;self.save();self.reject()
if __name__=="__main__":unittest.main(verbosity=2)
