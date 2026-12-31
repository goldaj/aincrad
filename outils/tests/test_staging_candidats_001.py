"""Tiny git fixture, no real game checkout, no Godot, no remote writes."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"plateau"))
import staging_candidats_001 as q

class Staging(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name);self.repo=self.root/"source";self.repo.mkdir()
        self.git("init","-q");self.git("config","user.name","Fixture");self.git("config","user.email","fixture@example.invalid")
        self.ecrire("jeu/monde/interieurs_001.json",json.dumps({"lieux":{}}));self.ecrire(q.INDEX,'{"format":"aincrad.adresses_interieurs/1","lieux":{}}\n');self.ecrire("jeu/project.godot","config_version=5")
        f=self.repo/"outils/plateau/index_interieurs_additions.py";f.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(Path(q.__file__).with_name(f.name),f)
        self.git("add",".");self.git("commit","-qm","base");self.base=self.git("rev-parse","HEAD")
        self.git("checkout","-qb","candidate-e00001")
        plan={"format":"aincrad.interieur/1","id":100001,"nom":"Fixture","rue":"Rue","seuil":[1.,2.],"dehors":[0.,1.],"recul":1.,"centre":[0.,850.,0.],"ambiance":"boutique","axe":[],"annexes":[],"pieces":[[0,0,1,1]],"stations":[["A",0,0]],"lumieres":[],"murs":[],"piliers":[],"volees":[],"vues":{"entree":[0,0,0]},"parcours":[[0,-1]]}
        self.ecrire("jeu/monde/interieurs_001_additions/e00001.json",json.dumps(plan))
        self.ecrire("jeu/art/interieurs_001/e00001.glb","fixture bytes only")
        self.ecrire("outils/plateau/interieur_e00001.py","# fixture")
        self.ecrire("sources/plateau/MaisonE00001.blend","fixture bytes only")
        self.ecrire("docs/atelier/001/e00001.md","# fixture")
        self.git("add",".");self.git("commit","-qm","candidate");self.candidat=self.git("rev-parse","HEAD")
        self.spec=[{"cle":"e00001","commits":[self.candidat]}]
        self.godot=self.root/"Godot.exe";self.godot.write_text("fixture")
        self.moteur={"godot":str(self.godot),"version":"fixture","sha256":"f"*64,"source_runtime_sha256":"e"*64}
        self.patch=patch.object(q,"moteur",return_value=self.moteur);self.patch.start();self.addCleanup(self.patch.stop)

    def git(self,*a):return q.git(self.repo,*a)
    def ecrire(self,nom,texte):
        p=self.repo/nom;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(texte,"utf-8")
    def plan(self):return q.planifier(self.repo,self.base,self.spec,self.godot)
    def worktree(self):
        w=self.root/"qa";self.git("worktree","add","-b","dot/interieurs001-qa-fixture",str(w),self.base);return w

    def test_exact_address_optional_sources(self):
        for cle in ("e00012","l0004","r0121"):
            paths=[f"outils/plateau/{cle}_blueprint.json",f"outils/plateau/fabriquer_{cle}.py",*[f"docs/atelier/{cle}-audit-{suffix}.json" for suffix in ("avant","apres","contract")]]
            for path in paths:self.assertTrue(q.chemin_admis(cle,path),path)
        for path in ("outils/plateau/e00013_blueprint.json","outils/plateau/fabriquer_e00013.py","docs/atelier/e00013-audit-avant.json","docs/atelier/e00012-audit-extra.json","docs/atelier/001/e00012-audit-avant.json","docs/atelier/e00012-any.json","outils/plateau/e00012_other.json","outils/plateau/e00012.py","outils/plateau/fabriquer_e00012_extra.py","outils/plateau/sub/e00012_blueprint.json","outils/plateau/../plateau/e00012_blueprint.json","outils/plateau/./e00012_blueprint.json","outils//plateau/e00012_blueprint.json","/outils/plateau/e00012_blueprint.json","outils\\plateau\\e00012_blueprint.json","docs/atelier/../atelier/e00012-audit-avant.json"):
            self.assertFalse(q.chemin_admis("e00012",path),path)

    def test_optional_sources_full_exact_stage(self):
        paths=["outils/plateau/e00001_blueprint.json","outils/plateau/fabriquer_e00001.py",*[f"docs/atelier/e00001-audit-{suffix}.json" for suffix in ("avant","apres","contract")]]
        for path in paths:self.ecrire(path,"{}" if path.endswith(".json") else "# source only")
        self.git("add",".");self.git("commit","-qm","optional exact addresses");self.spec[0]["commits"].append(self.git("rev-parse","HEAD"))
        m=self.plan();record=m["candidats"][0];self.assertEqual(len(record["artefacts"]),10)
        self.assertTrue(set(paths)<=set(record["artefacts"]))
        for path in paths:self.assertEqual(record["artefacts"][path],q.blob(self.repo,record["final"],path))
        w=self.worktree();r=q.stager(m,w,self.root/"staging.json")
        for path in paths:
            self.assertEqual(q.blob(w,r["commit"],path),record["artefacts"][path])
            self.assertEqual(r["artefacts_worktree_sha256"][path],hashlib.sha256((w/path).read_bytes()).hexdigest())
        self.assertEqual(q.git(w,"status","--porcelain"),"")

    def test_refuse_arbitrary_auxiliary_commit_path(self):
        self.ecrire("outils/plateau/fabriquer_e00002.py","# another address")
        self.git("add",".");self.git("commit","-qm","other address")
        self.spec[0]["commits"].append(self.git("rev-parse","HEAD"))
        with self.assertRaises(ValueError):self.plan()

    def test_isolation_paths_and_exact_stage(self):
        m=self.plan();w=self.worktree();preuve=self.root/"staging.json";r=q.stager(m,w,preuve)
        self.assertEqual(len(r["candidats"]),1);self.assertFalse(r["fusion_autorisee"]);self.assertTrue(r["qa_requise"])
        self.assertEqual(q.revision(self.repo,"HEAD"),self.candidat)
        self.assertTrue((w/"jeu/art/interieurs_001/e00001.glb").is_file())
        self.assertEqual(q.blob(w,r["commit"],"jeu/art/interieurs_001/e00001.glb"),m["candidats"][0]["artefacts"]["jeu/art/interieurs_001/e00001.glb"])
        self.assertIn("e00001",q.lire(w/q.INDEX)["lieux"]);self.assertEqual(q.git(w,"status","--porcelain"),"")
        self.assertEqual(q.git(self.repo,"status","--porcelain"),"")

    def test_refus_commit_etranger(self):
        self.ecrire("jeu/plateau/moteur.gd","changement interdit");self.git("add",".");self.git("commit","-qm","interdit");self.spec[0]["commits"].append(self.git("rev-parse","HEAD"))
        with self.assertRaisesRegex(ValueError,"non isolée"):self.plan()

    def test_refus_hash_modifie(self):
        m=self.plan();nom=next(iter(m["candidats"][0]["artefacts"]));m["candidats"][0]["artefacts"][nom]["sha256_git"]="0"*64
        with self.assertRaisesRegex(ValueError,"SHA-256"):q.verifier_manifest(m)

    def test_base_contenant_candidat_identique_signalee(self):
        m=q.planifier(self.repo,self.candidat,self.spec,self.godot)
        c=m["candidats"][0]
        self.assertEqual(c["statut"],"deja_present")
        self.assertEqual(set(c["presents"]),set(c["artefacts"]))

    def test_refus_base_artefact_different(self):
        self.git("checkout","-qb","autre-base",self.base)
        self.ecrire("jeu/art/interieurs_001/e00001.glb","autre contenu")
        self.git("add",".");self.git("commit","-qm","conflit")
        with self.assertRaisesRegex(ValueError,"déjà présent mais différent"):
            q.planifier(self.repo,self.git("rev-parse","HEAD"),self.spec,self.godot)

    def test_refus_clefs_dupliquees(self):
        with self.assertRaisesRegex(ValueError,"dupliquée"):
            q.planifier(self.repo,self.base,self.spec+self.spec,self.godot)

    def test_refus_worktree_sale(self):
        w=self.worktree();(w/"travail-local.txt").write_text("préserver")
        with self.assertRaisesRegex(ValueError,"non propre"):q.stager(self.plan(),w,self.root/"preuve.json")
        self.assertTrue((w/"travail-local.txt").is_file())

    def test_refus_ecraser_source(self):
        with self.assertRaisesRegex(ValueError,"distinct"):q.stager(self.plan(),self.repo,self.root/"preuve.json")

    def test_rejeu_exige_revue_et_qa(self):
        m=self.plan();w=self.worktree();r=q.stager(m,w,self.root/"staging.json");rapport=self.root/"rapport.json";revue=self.root/"revue.json";plan=self.root/"qa-plan.json"
        phases=[{"cle":"e00001","phase":p,"statut":"technique_ok"} for p in ("geometrie","marche","jour","soir")]
        q.ecrire(rapport,{"commit":r["commit"],"provenance_verifiee":True,"maisons":{"e00001":{"statut":"revue_visuelle_requise","phases":phases}}})
        q.ecrire(plan,{"commit":r["commit"],"repo":str(w),"godot_sha256":self.moteur["sha256"],"godot_version":self.moteur["version"],"empreintes":{q.INDEX:r["manifeste_adresses_sha256"],**r["artefacts_worktree_sha256"]},"phases":phases})
        q.ecrire(revue,{"cle":"e00001","statut":"accepte","commit":r["commit"],"rapport_sha256":q.fichier_sha(rapport),"plan_qa_sha256":q.fichier_sha(plan),"artefacts_sha256_git":{n:a["sha256_git"] for n,a in m["candidats"][0]["artefacts"].items()},"reviseur":"Fixture indépendante"})
        nouvelle=q.rejeu(m,r,plan,rapport,revue,"e00001",self.base,self.godot);self.assertTrue(nouvelle["validation_anterieure"]["retest_obligatoire"]);self.assertFalse(nouvelle["fusion_autorisee"])
        revue.write_text('{}')
        with self.assertRaisesRegex(ValueError,"Revue visuelle"):q.rejeu(m,r,plan,rapport,revue,"e00001",self.base,self.godot)
        mauvais=q.lire(plan);mauvais["phases"]=[phases[0]]*4;plan.write_text(json.dumps(mauvais))
        with self.assertRaisesRegex(ValueError,"phases distinctes"):q.rejeu(m,r,plan,rapport,revue,"e00001",self.base,self.godot)

    def fixture_import(self, extra=None, remap_extra=""):
        m=self.plan();w=self.worktree();staging=self.root/"staging.json";r=q.stager(m,w,staging)
        remap="jeu/art/interieurs_001/e00001.glb.import"
        path=".godot/imported/e00001.glb-"+"a"*32+".scn"
        text=f'importer="scene"\ntype="PackedScene"\nsource_file="res://art/interieurs_001/e00001.glb"\npath="res://{path}"\ndest_files=["res://{path}"]\nimport_script/path=""\nmaterials/extract=0\n_subresources={{}}\n'
        (w/remap).write_text(text+remap_extra,encoding="utf-8",newline="\n")
        if extra:
            f=w/extra;f.parent.mkdir(parents=True,exist_ok=True);f.write_text("foreign\n")
        q.git(w,"add",".");q.git(w,"commit","-qm","import metadata")
        commit=q.git(w,"rev-parse","HEAD")
        phases=[{"cle":"e00001","phase":p,"statut":"technique_ok"} for p in ("geometrie","marche","jour","soir")]
        plan=self.root/"qa-plan.json";rapport=self.root/"rapport.json";revue=self.root/"revue.json"
        q.ecrire(plan,{"commit":commit,"repo":str(w),"godot_sha256":self.moteur["sha256"],"godot_version":self.moteur["version"],
                      "empreintes":{q.INDEX:r["manifeste_adresses_sha256"],**r["artefacts_worktree_sha256"],remap:q.fichier_sha(w/remap),"jeu/"+path:"b"*64,"jeu/"+path.removesuffix(".scn")+".md5":"c"*64},"phases":phases})
        q.ecrire(rapport,{"commit":commit,"provenance_verifiee":True,"maisons":{"e00001":{"statut":"revue_visuelle_requise","phases":phases}}})
        q.ecrire(revue,{"cle":"e00001","statut":"accepte","commit":commit,"rapport_sha256":q.fichier_sha(rapport),"plan_qa_sha256":q.fichier_sha(plan),
                        "artefacts_sha256_git":{n:a["sha256_git"] for n,a in m["candidats"][0]["artefacts"].items()},"reviseur":"Fixture"})
        return m,r,staging,plan,rapport,revue,remap,w

    def test_import_attestation_and_replay_materializes_exact_remap(self):
        m,r,staging,plan,rapport,revue,remap,w=self.fixture_import()
        sha0=q.fichier_sha(staging);att=q.preuve_import(m,r,q.lire(plan),sha0,q.fichier_sha(plan))
        a=self.root/"import.json";q.ecrire(a,att)
        with self.assertRaisesRegex(ValueError,"Attestation import"):
            q.rejeu(m,r,plan,rapport,revue,"e00001",self.base,self.godot)
        new=q.rejeu(m,r,plan,rapport,revue,"e00001",self.base,self.godot,a,sha0)
        self.assertEqual(q.fichier_sha(staging),sha0)
        self.assertTrue(new["validation_anterieure"]["retest_obligatoire"])
        w2=self.root/"qa2";self.git("worktree","add","-b","dot/interieurs001-qa-fixture2",str(w2),self.base)
        r2=q.stager(new,w2,self.root/"rejeu-staging.json")
        self.assertEqual(q.blob(w2,r2["commit"],remap)["blob"],att["remaps"][remap]["blob"])
        self.assertTrue(r2["import_requis"])
        self.assertFalse(r2["fusion_autorisee"])

    def test_import_refuses_foreign_file(self):
        m,r,staging,plan,*_=self.fixture_import("jeu/project.godot")
        with self.assertRaisesRegex(ValueError,"non autorisé"):
            q.preuve_import(m,r,q.lire(plan),q.fichier_sha(staging),q.fichier_sha(plan))

    def test_import_refuses_foreign_remap(self):
        m,r,staging,plan,*_=self.fixture_import("jeu/art/interieurs_001/e00002.glb.import")
        with self.assertRaisesRegex(ValueError,"non autorisé"):
            q.preuve_import(m,r,q.lire(plan),q.fichier_sha(staging),q.fichier_sha(plan))

    def test_import_refuses_duplicate_remap_key(self):
        m,r,staging,plan,*_=self.fixture_import(remap_extra='import_script/path="res://elsewhere.gd"\n')
        with self.assertRaisesRegex(ValueError,"dupliquée"):
            q.preuve_import(m,r,q.lire(plan),q.fichier_sha(staging),q.fichier_sha(plan))


if __name__=="__main__":unittest.main()
