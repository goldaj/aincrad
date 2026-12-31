"""Tests sans Blender/Godot, GPU ni bureau interactif; témoins négatifs inclus."""
from pathlib import Path
import hashlib
import json
import struct
import sys
import tempfile
import unittest
from unittest.mock import patch
import zlib

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "plateau"))
import file_qa_interieurs_001 as qa


def chunk(kind, data):
    return struct.pack(">I",len(data)) + kind + data + struct.pack(">I",zlib.crc32(kind+data))


def image(width=1440,height=810):
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB",width,height,8,2,0,0,0))
            +chunk(b"IDAT",zlib.compress((b"\0"*(width*3+1))*height))+chunk(b"IEND",b""))


class FileQA(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        self.keys=["e00003","r0000"]
        self.phases=qa.commandes(self.root, self.root/"Godot.exe", self.root/"sortie", self.keys,
                                {k:["vue"] for k in self.keys})
        self.out=self.root/"sortie"
        self.phase=self.phases[2]
        self.rep=self.out/self.phase["dossier"]
        self.rep.mkdir(parents=True)
        self.plan={"commit":"fixture","cles":self.keys,"phases":self.phases}

    def produire(self, *, code=0, erreur="", bilan="Accès 001    42 contrôles, 0 écarts", trajet=True, capture=True, provenance=True):
        texte=("Seuil e00003 • 41 contrôles cumulés, 0 écarts, 10 m à pied\n" if trajet else "")+bilan+"\n"
        (self.rep/"sortie.log").write_text(texte,"utf-8")
        (self.rep/"erreurs.log").write_text(erreur,"utf-8")
        if capture:
            dest=self.rep/"captures";dest.mkdir(exist_ok=True)
            (dest/"2-e00003-vue.png").write_bytes(image())
        qa.recu_phase(self.out,self.plan,self.phase,"debut",code,provenance,1.2)

    def test_captures_niveaux_requises_pour_plan_superpose(self):
        plan={"id":100008,"superpose":True,"pieces":[[0,0,1,1,0],[0,0,1,1,3.77],[0,0,1,1,7.035],[1,1,1,1,3.77]]}
        self.assertEqual(qa.captures_niveaux(plan),{"plan_niveau_0","plan_niveau_1","plan_niveau_2"})
        plan["superpose"]=False
        self.assertEqual(qa.captures_niveaux(plan),set())
        plan.update(id=1005,superpose=True)
        self.assertEqual(qa.captures_niveaux(plan),set())

    def test_commandes_separees_et_integrales(self):
        self.assertEqual(len(self.phases),8)
        self.assertEqual(len(set(p["dossier"] for p in self.phases)),8)
        for idx, p in enumerate(self.phases):
            c=p["commande"]
            self.assertNotIn("--controle",c)
            self.assertNotIn("--court",c)
            self.assertIn("--cadre=tout",c)
            self.assertEqual("--graphique" in c,idx%4 in (2,3))
            self.assertEqual("--clavier" in c,idx%4!=0)
        self.assertIn("--soir=1",self.phases[3]["commande"])

    def test_logs_et_images_suffisent_aux_controles_pas_a_la_revue(self):
        self.produire()
        r=qa.bilan_phase(self.out,self.phase)
        self.assertEqual(r["statut"],"technique_ok")
        self.assertEqual(r["controles"],42)
        self.assertEqual(len(r["images"]),1)
        with patch.object(qa,"comparer"):
            rapport=qa.agreger(self.out,self.plan)
        self.assertFalse(rapport["validation_visuelle"])
        self.assertFalse(rapport["fusion_autorisee"])
        self.assertEqual(rapport["maisons"]["e00003"]["statut"],"non_qualifie")

    def test_rapport_complet_reste_a_revoir(self):
        with patch.object(qa,"comparer"),patch.object(qa,"bilan_phase",side_effect=lambda _,p,**kw:{
            "cle":p["cle"],"statut":"technique_ok","controles":42,"images":{}}):
            r=qa.agreger(self.out,self.plan)
        self.assertEqual(r["maisons"]["e00003"]["statut"],"revue_visuelle_requise")
        self.assertFalse(r["fusion_autorisee"])

    def test_refus_code_non_nul(self):
        self.produire(code=1)
        self.assertEqual(qa.bilan_phase(self.out,self.phase)["statut"],"refuse")

    def test_refus_erreur_moteur_meme_code_zero(self):
        self.produire(erreur="SCRIPT ERROR: Parse Error\n")
        self.assertIn("erreur moteur signalée",qa.bilan_phase(self.out,self.phase)["motifs"])

    def test_refus_absence_de_bilan_nomme(self):
        self.produire(trajet=False,bilan="Accès 001    42 contrôles, 0 écarts\nAccès 001    41 contrôles, 0 écarts")
        r=qa.bilan_phase(self.out,self.phase)
        self.assertIn("bilan final unique absent",r["motifs"])
        self.assertIn("preuve du trajet de cette maison absente",r["motifs"])

    def test_refus_image_manquante(self):
        self.produire(capture=False)
        self.assertEqual(qa.bilan_phase(self.out,self.phase)["statut"],"refuse")

    def test_refus_corruption_et_modification_apres_recu(self):
        self.produire()
        p=self.rep/"captures"/"2-e00003-vue.png"
        p.write_bytes(image()[:-12])
        self.assertIsNone(qa.png(p))
        self.assertEqual(qa.bilan_phase(self.out,self.phase)["statut"],"refuse")
        p.write_bytes(image(width=1280))
        self.assertIsNone(qa.png(p))
        (self.rep/"sortie.log").write_text("modifié","utf-8")
        self.assertIn("journal différent du reçu: sortie.log",qa.bilan_phase(self.out,self.phase)["motifs"])

    def test_refus_provenance(self):
        self.produire(provenance=False)
        self.assertIn("provenance des entrées non vérifiée",qa.bilan_phase(self.out,self.phase)["motifs"])

    def test_cache_importe_valide_et_perime(self):
        glb=qa.ASSETS/"e00003.glb"
        source=self.root/glb; source.parent.mkdir(parents=True); source.write_bytes(b"glb")
        scn=self.root/"jeu/.godot/imported/e00003.glb-hash.scn"
        scn.parent.mkdir(parents=True); scn.write_bytes(b"scene")
        source.with_suffix(".glb.import").write_text('path="res://.godot/imported/e00003.glb-hash.scn"\n')
        scn.with_suffix(".md5").write_text(f'source_md5="{hashlib.md5(b"glb").hexdigest()}"\ndest_md5="{hashlib.md5(b"scene").hexdigest()}"\n')
        self.assertEqual(len(qa.cache_importe(self.root,glb)),3)
        source.write_bytes(b"new")
        with self.assertRaisesRegex(ValueError,"périmé"):
            qa.cache_importe(self.root,glb)

    def test_file_ne_peut_pas_etre_lancee_deux_fois(self):
        with qa.verrou(self.out):
            with self.assertRaises(FileExistsError):
                with qa.verrou(self.out): pass
        self.assertFalse((self.out/"execution.lock").exists())

    def test_refus_compteurs_niveaux_manquants(self):
        self.phase["niveaux"]= [0,1]
        self.produire()
        self.assertIn("compteurs de niveaux absents ou ambigus",qa.bilan_phase(self.out,self.phase)["motifs"])

    def test_sans_recu_aucune_validation(self):
        self.assertEqual(qa.bilan_phase(self.out,self.phase)["statut"],"incomplet")

    def test_refus_plan_sans_parcours_et_prefixe_nom_reserve(self):
        plan={"vues":{"vue":[]},"parcours":[],"id":100003}
        p=self.root/qa.PLANS/"e00003.json";p.parent.mkdir(parents=True);p.write_text(json.dumps(plan))
        idx=self.root/qa.INDEX;idx.write_text("indice")
        with patch.object(qa,"construire",return_value="indice"),patch.object(qa,"adresse"):
            with self.assertRaisesRegex(ValueError,"marche"):
                qa.verifier_preconditions(self.root,["e00003"])
            plan.update(parcours=[[0,-1]],vues={"fin_parcours":[]});p.write_text(json.dumps(plan))
            noms=qa.verifier_preconditions(self.root,["e00003"])["e00003"]
            self.assertIn("fin_parcours",noms)
            self.assertIn("vue-fin_parcours",noms)
            plan.update(superpose=True,pieces=[[0,0,2,2,0],[0,0,2,2,4.2],[0,0,2,2,8.4]])
            p.write_text(json.dumps(plan))
            noms=qa.verifier_preconditions(self.root,["e00003"])["e00003"]
            self.assertEqual({v for v in noms if v.startswith("plan_niveau_")},{"plan_niveau_0","plan_niveau_1","plan_niveau_2"})
            phases=qa.commandes(self.root, self.root/"godot.exe", self.out,["e00003"],{"e00003":noms})
            self.assertEqual(phases[1]["niveaux"],[0,1,2])
            self.assertIn("plan_niveau_2",phases[2]["captures"])
            plan["vues"]["plan_niveau_1"]=[];p.write_text(json.dumps(plan))
            with self.assertRaisesRegex(ValueError,"ambigus"):
                qa.verifier_preconditions(self.root,["e00003"])
            del plan["vues"]["plan_niveau_1"]
            plan["vues"]["vue-fin_parcours"]=[];p.write_text(json.dumps(plan))
            with self.assertRaisesRegex(ValueError,"ambigus"):
                qa.verifier_preconditions(self.root,["e00003"])


if __name__=="__main__":
    unittest.main()
