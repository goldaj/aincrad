"""Fixture Git minuscule; aucun moteur ou rendu."""
from pathlib import Path
import copy
import hashlib
import json
import sys
import tempfile
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"plateau"))
import comparer_dependances_qa_001 as q

class Comparaison(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.r=Path(self.temp.name)
        self.git("init","-q")
        self.git("config","user.name","Fixture")
        self.git("config","user.email","fixture@example.invalid")
        self.cle="e00001"
        self.plan="jeu/monde/interieurs_001_additions/e00001.json"
        self.asset="jeu/art/interieurs_001/e00001.glb"
        self.remap=self.asset+".import"
        self.scn="jeu/.godot/imported/e00001.glb-"+"a"*32+".scn"
        self.md5=self.scn[:-4]+".md5"
        for p in (*q.QA,"jeu/project.godot","jeu/monde/interieurs_001.json","jeu/rendu/sol.gdshader","jeu/art/bati.glb"):
            self.write(p,"fixture\n")
        self.write(self.plan,json.dumps({"id":100001})+"\n")
        self.write(self.asset,"fixture GLB")
        self.write(self.remap,'path="res://'+self.scn[4:]+'"\n')
        self.reg={"format":"aincrad.adresses_interieurs/1","lieux":{"e00001":{"id":100001,"seuil":[0,0]},"e00002":{"id":100002,"seuil":[100,100]}}}
        self.registre()
        self.write("jeu/art/interieurs_001/e00002.glb","autre")
        self.base=self.commit("base")
        self.a=self.qa(self.base)

    def git(self,*a):return q.git(self.r,*a)
    def write(self,p,s):
        f=self.r/p;f.parent.mkdir(parents=True,exist_ok=True)
        f.write_text(s,encoding="utf-8",newline="\n")
    def registre(self):self.write(q.INDEX,json.dumps(self.reg)+"\n")
    def commit(self,msg):
        self.git("add",".");self.git("commit","-qm",msg)
        return self.git("rev-parse","HEAD")
    def qa(self,c):
        req=q.raw_requis(self.r,c,self.cle)|{q.INDEX}
        hashes={x:hashlib.sha256((self.r/x).read_bytes() if (self.r/x).is_file() else b"cache witness").hexdigest() for x in req}
        phases=[{"cle":self.cle,"phase":k,"script":k,
                 "commande":["python","launcher",*(["--graphique"] if k in ("jour","soir") else []),"--","--jouer","--profils=2","--sortie=out/"+k],
                 "captures":[],"niveaux":[]} for k in ("geometrie","marche","jour","soir")]
        return {"format":q.QA_FORMAT,"commit":c,"cles":[self.cle],"empreintes":hashes,"phases":phases,"godot_sha256":"a"*64,"godot_version":"fixture"}
    def test_exact_and_path_independent(self):
        b=copy.deepcopy(self.a)
        b["phases"][2]["commande"][-1]="--sortie=ailleurs"
        out=q.comparer(self.r,self.a,b,self.cle)
        self.assertTrue(out["identite_technique_mesuree"])
        self.assertFalse(out["parite_visuelle_demontree"])
        self.assertTrue(out["retest_obligatoire"])
        self.assertFalse(out["fusion_autorisee"])
    def test_other_house_remote_flagged(self):
        self.reg["lieux"]["e00002"]["seuil"]=[200,200]
        self.registre(); self.write("jeu/art/interieurs_001/e00002.glb","new")
        b=self.qa(self.commit("distant"))
        out=q.comparer(self.r,self.a,b,self.cle)
        self.assertTrue(out["identite_technique_mesuree"])
        self.assertTrue(out["contexte_global_a_revoir"])
        self.assertEqual(len(out["autres_maisons_modifiees"]),1)
    def test_neighbor_blocks(self):
        self.reg["lieux"]["e00002"]["seuil"]=[3,4]; self.registre()
        out=q.comparer(self.r,self.a,self.qa(self.commit("neighbor")),self.cle)
        self.assertFalse(out["identite_technique_mesuree"])
        self.assertEqual(len(out["differences"]["voisins"]),1)
    def test_shader_blocks(self):
        self.write("jeu/rendu/sol.gdshader","changed\n")
        out=q.comparer(self.r,self.a,self.qa(self.commit("shader")),self.cle)
        self.assertFalse(out["identite_technique_mesuree"])
        self.assertIn("jeu/rendu/sol.gdshader",[d["chemin"] for d in out["differences"]["arbre"]])
    def test_plan_and_glb_blocks(self):
        self.write(self.plan,json.dumps({"id":100001,"x":1})+"\n")
        self.write(self.asset,"different")
        out=q.comparer(self.r,self.a,self.qa(self.commit("house")),self.cle)
        self.assertFalse(out["identite_technique_mesuree"])
        self.assertEqual(len(out["differences"]["raw"]),2)
    def test_profile_binary_cache_changes(self):
        b=copy.deepcopy(self.a); b["godot_sha256"]="b"*64
        b["phases"][2]["commande"][4]="--profils=1"
        b["empreintes"][self.scn]="c"*64
        out=q.comparer(self.r,self.a,b,self.cle)
        for k in ("profil","raw","moteur"):
            self.assertTrue(out["differences"][k])
        self.assertFalse(out["identite_technique_mesuree"])
    def test_missing_cache_refused(self):
        b=copy.deepcopy(self.a); del b["empreintes"][self.md5]
        with self.assertRaisesRegex(ValueError,"manquantes"):
            q.comparer(self.r,self.a,b,self.cle)

if __name__=="__main__":unittest.main()
